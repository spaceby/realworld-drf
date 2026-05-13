from typing import Any, cast, override

from django.utils.text import slugify
from rest_framework import serializers

from apps.users.serializers import ProfileDetailSerializer
from apps.utils.serializers import NullCharFieldsMixin

from .models import Article, Comment, Tag


class CreatableSlugRelatedField(serializers.SlugRelatedField):
    @override
    def to_internal_value(self, data: str) -> Any:
        qs = self.get_queryset()
        if qs is None:
            self.fail('invalid')
        return qs.get_or_create(**{self.slug_field: data})[0]  # type: ignore  # noqa: PGH003


class ArticleDetailSerializer(NullCharFieldsMixin, serializers.ModelSerializer):
    tagList = CreatableSlugRelatedField(  # noqa: N815
        source='tags',
        slug_field='name',
        many=True,
        queryset=Tag.objects.all(),
        required=False,
    )
    favorited = serializers.SerializerMethodField()
    favoritesCount = serializers.SerializerMethodField()  # noqa: N815
    author = ProfileDetailSerializer(read_only=True)

    class Meta:  # type: ignore[bad-override]
        model = Article
        fields: tuple[str, ...] = (
            'slug',
            'title',
            'description',
            'body',
            'tagList',
            'createdAt',
            'updatedAt',
            'favorited',
            'favoritesCount',
            'author',
        )
        extra_kwargs: dict[str, Any] = {
            'title': {'error_messages': {'blank': "can't be blank"}, 'allow_blank': False},
            'description': {'error_messages': {'blank': "can't be blank"}, 'allow_blank': False},
            'body': {'error_messages': {'blank': "can't be blank"}, 'allow_blank': False},
            'createdAt': {'source': 'created_at'},
            'updatedAt': {'source': 'updated_at'},
        }
        read_only_fields: tuple[str, ...] = ('slug', 'createdAt', 'updatedAt', 'favorited', 'favoritesCount', 'author')

    def get_favorited(self, article: Article) -> bool:
        if self.context['user'] is None:
            return False
        if hasattr(article, 'is_favorited'):
            return article.is_favorited
        return cast('bool', self.context['user'].favorites.filter(id=article.id).exists())

    def get_favoritesCount(self, article: Article) -> int:  # noqa: N802
        if hasattr(article, 'favorites_count'):
            return article.favorites_count
        return article.favorites.count()


class ArticleSerializer(serializers.ModelSerializer):
    article = ArticleDetailSerializer(source='*')

    class Meta:  # type: ignore[bad-override]
        model = Article
        fields = ('article',)

    def _slugify(self, string: str, suffix: str) -> str:
        return slugify(f'{string} {suffix}')

    @override
    def create(self, validated_data: dict[str, Any]) -> Article:
        validated_data['author'] = self.context['user']
        validated_data['slug'] = self._slugify(validated_data['title'], 'none')
        article: Article = super().create(validated_data)
        article.slug = self._slugify(validated_data['title'], str(article.id))
        article.save()
        return article

    @override
    def update(self, instance: Article, validated_data: dict[str, Any]) -> Article:
        validated_data['author'] = self.context['user']
        if 'title' in validated_data:
            validated_data['slug'] = self._slugify(validated_data['title'], str(instance.id))
        return cast('Article', super().update(instance, validated_data))


class ArticleListDetailSerializer(ArticleDetailSerializer):
    class Meta(ArticleDetailSerializer.Meta):
        fields = tuple(k for k in ArticleDetailSerializer.Meta.fields if k != 'body')


class CommentDetailSerializer(NullCharFieldsMixin, serializers.ModelSerializer):
    author = ProfileDetailSerializer(read_only=True)

    class Meta:  # type: ignore[bad-override]
        model = Comment
        fields: tuple[str, ...] = ('id', 'createdAt', 'updatedAt', 'body', 'author')
        extra_kwargs: dict[str, Any] = {
            'createdAt': {'source': 'created_at'},
            'updatedAt': {'source': 'updated_at'},
            'body': {'error_messages': {'blank': "can't be blank"}, 'allow_blank': False},
        }
        read_only_fields: tuple[str, ...] = ('id', 'createdAt', 'updatedAt', 'author')


class CommentSerializer(serializers.ModelSerializer):
    comment = CommentDetailSerializer(source='*')

    class Meta:  # type: ignore[bad-override]
        model = Comment
        fields = ('comment',)

    @override
    def create(self, validated_data: dict[str, Any]) -> Comment:
        validated_data['author'] = self.context['user']
        validated_data['article'] = self.context['article']
        return cast('Comment', super().create(validated_data))

    @override
    def update(self, instance: Comment, validated_data: dict[str, Any]) -> Comment:
        validated_data['author'] = self.context['user']
        validated_data['article'] = self.context['article']
        return cast('Comment', super().update(instance, validated_data))


class TagsSerializer(serializers.Serializer):
    tags = CreatableSlugRelatedField(many=True, read_only=True, slug_field='name')

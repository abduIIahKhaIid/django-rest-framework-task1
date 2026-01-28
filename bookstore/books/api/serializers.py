from datetime import date
from ..models import Book, Author, Genre
from rest_framework import serializers



class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name']


class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer( read_only=True)
    author_id = serializers.PrimaryKeyRelatedField(queryset=Author.objects.all(), source='author', write_only=True)
    days_since_published = serializers.SerializerMethodField()
    genres = serializers.SlugRelatedField( many=True, queryset=Genre.objects.all(), slug_field='name' )
    class Meta:
        model = Book
        fields = '__all__'

    
    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Title must be at least 3 characters long")
        return value

    def validate(self, data):
        if data['published_date'] > date.today():
            raise serializers.ValidationError("Published date cannot be in the future")
        return data

    
    def get_days_since_published(self, obj):
        return (date.today() - obj.published_date).days







class AuthorNameField(serializers.RelatedField):
    def to_representation(self, value):
        return {
            "id": value.id,
            "name": value.name
        }
    

class BookHyperlinkedSerializer(serializers.HyperlinkedModelSerializer):
    author = AuthorNameField(read_only=True)
    class Meta:
        model = Book
        fields = '__all__'


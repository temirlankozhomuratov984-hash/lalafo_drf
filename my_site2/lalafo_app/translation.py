from modeltranslation.translator import TranslationOptions,register
from .models import Category,Product


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields =('Category_name',)


@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields =('Product_name', 'description')

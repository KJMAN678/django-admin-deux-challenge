# myapp/djadmin.py
from djadmin import ModelAdmin, register, Layout, Field, Fieldset, Row
from .models import Book


@register(Book)
class BookAdmin(ModelAdmin):
    list_display = ["title", "author", "published_date"]
    search_fields = ["title", "author"]
    list_filter = ["published_date"]

    # Optional: Customize form layout
    layout = Layout(
        Fieldset(
            "Book Information",
            Field("title"),
            Row(
                Field("author", css_classes=["flex-1", "pr-2"]),
                Field("published_date", css_classes=["flex-1", "pl-2"]),
            ),
        ),
        Fieldset(
            "Content",
            Field("description", widget="textarea", attrs={"rows": 6}),
        ),
        Fieldset(
            "Price",
            Field("price"),
        ),
    )

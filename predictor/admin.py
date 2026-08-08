from django.contrib import admin
from .models import PredictionHistory

@admin.register(PredictionHistory)
class PredictionHistoryAdmin(admin.ModelAdmin):
    list_display  = ('user', 'result', 'best_model', 'best_accuracy', 'created_at')
    list_filter   = ('result', 'best_model')
    search_fields = ('user__username',)

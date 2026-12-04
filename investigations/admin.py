
from django.contrib import admin
from .models import Case, Suspect, Evidence, WitnessStatement, Riddle


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):

    list_display = (
        'case_number',
        'title',
        'difficulty',
        'location',
        'status'
    )

    list_filter = ('difficulty', 'status')

    search_fields = ('case_number', 'title', 'victim_name')

    fields = (
        'case_number',
        'title',
        'difficulty',
        'location',
        'incident_date',
        'victim_name',
        'victim_age',
        'opening_story',
        'case_description',
        'estimated_time',
        'reward_coins',
        'status',
    )

@admin.register(Suspect)
class SuspectAdmin(admin.ModelAdmin):
    list_display = ('name', 'case', 'age', 'occupation')
    search_fields = ('name', 'case__title')


@admin.register(Evidence)
class EvidenceAdmin(admin.ModelAdmin):
    list_display = ('title', 'case', 'evidence_type', 'is_hidden')
    list_filter = ('evidence_type', 'is_hidden')
    search_fields = ('title', 'case__title')


@admin.register(WitnessStatement)
class WitnessStatementAdmin(admin.ModelAdmin):
    list_display = ('witness_name', 'case', 'suspect')
    search_fields = ('witness_name', 'case__title')


@admin.register(Riddle)
class RiddleAdmin(admin.ModelAdmin):
    list_display = ('title', 'case', 'stage_number')
    list_filter = ('case',)
    search_fields = ('title', 'question')

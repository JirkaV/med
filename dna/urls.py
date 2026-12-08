from django.urls import path
from . import views

urlpatterns = [
    path('sample_matching/', views.match_dna_sample, name='match_dna_sample'),
    path('sample_matching/print/', views.dna_comparison_for_print,
                                    name='dna_comparison_for_print'),

    path('sequencer/', views.sequencer, name='sequencer'),
    path('sequencer/select-reference/', views.sequencer_select_reference,
                                         name='sequencer_select_reference'),
    path('sequencer/input-reference/', views.sequencer_input_reference,
                                         name='sequencer_input_reference'),
    path('sequencer/sample/add/', views.add_to_sequencer, name='add_to_sequence'),
    path('sequencer/sample/delete/<int:sample_id>/', views.sequencer_delete_sample,
                                                         name='sequencer_delete_sample'),
    path('sequencer/reset/', views.reset_sequencer, name='reset_sequence'),
    path('sequencer/result/print/', views.sequencer_result_for_print,
                                     name='sequencer_result_for_print'),
]

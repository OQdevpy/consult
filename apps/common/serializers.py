from rest_framework import serializers

from apps.common.models import Branch, QuestionAnswer



class QuestionAnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuestionAnswer
        fields = ['id', 'question_uz', 'question_ru', 'question_cry', 'answer_uz', 'answer_ru', 'answer_cry']


class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = ['id', 'name', 'region', 'inn', 'address']
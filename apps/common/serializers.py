from parler_rest.serializers import TranslatableModelSerializer, TranslatedFieldsField
from apps.common.models import QuestionAnswer


class QuestionAnswerSerializer(TranslatableModelSerializer):
    translations = TranslatedFieldsField(shared_model=QuestionAnswer)

    class Meta:
        model = QuestionAnswer
        fields = ['id', 'translations']


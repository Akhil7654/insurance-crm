from rest_framework import serializers

from .models import (
    Client,
    VehicleInsurance,
    HealthInsurance,
    InvestmentDetails,
    InvestmentConversion,
    Quote,
    Note,
    Document,
    LeadConversion,
    EMIDetails,
)


class VehicleInsuranceSerializer(serializers.ModelSerializer):
    class Meta:
        model = VehicleInsurance
        fields = '__all__'


class HealthInsuranceSerializer(serializers.ModelSerializer):
    class Meta:
        model = HealthInsurance
        fields = '__all__'


class InvestmentDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestmentDetails
        fields = '__all__'


class InvestmentConversionSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestmentConversion
        fields = '__all__'


class ClientSerializer(serializers.ModelSerializer):
    vehicle_details = VehicleInsuranceSerializer(read_only=True)
    health_details = HealthInsuranceSerializer(read_only=True)
    investment_details = InvestmentDetailsSerializer(read_only=True)

    class Meta:
        model = Client
        fields = [
            'id',
            'name',
            'mobile',
            'place',
            'insurance_type',
            'created_at',
            'is_converted',
            'vehicle_details',
            'health_details',
            'investment_details',
        ]


class QuoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quote
        fields = '__all__'


class NoteSerializer(serializers.ModelSerializer):
    client_name = serializers.CharField(source="client.name", read_only=True)
    client_insurance_type = serializers.CharField(source="client.insurance_type", read_only=True)
    follow_up_time = serializers.TimeField(
        required=False,
        allow_null=True,
        input_formats=["%H:%M", "%H:%M:%S", "iso-8601"],
    )

    def to_internal_value(self, data):
        if isinstance(data, dict) and data.get("follow_up_time") == "":
            data = {**data, "follow_up_time": None}
        return super().to_internal_value(data)

    class Meta:
        model = Note
        fields = [
            "id", "client", "client_name", "client_insurance_type",
            "text", "follow_up_date", "follow_up_time", "reminder", "priority",
            "created_at", "completed",
        ]


class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = '__all__'


class LeadConversionSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeadConversion
        fields = "__all__"


class EMIDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = EMIDetails
        fields = '__all__'


class ClientDetailSerializer(serializers.ModelSerializer):
    vehicle_details = VehicleInsuranceSerializer(read_only=True)
    health_details = HealthInsuranceSerializer(read_only=True)
    investment_details = InvestmentDetailsSerializer(read_only=True)
    quotes = QuoteSerializer(many=True, read_only=True)
    emi_details = EMIDetailsSerializer(many=True, read_only=True)
    notes = NoteSerializer(many=True, read_only=True)
    documents = DocumentSerializer(many=True, read_only=True)
    conversions = LeadConversionSerializer(many=True, read_only=True)
    investment_conversions = InvestmentConversionSerializer(many=True, read_only=True)

    class Meta:
        model = Client
        fields = [
            'id', 'name', 'mobile', 'place', 'insurance_type', 'created_at', 'is_converted',
            'vehicle_details', 'health_details', 'investment_details', 'emi_details',
            'quotes', 'notes', 'documents', 'conversions', 'investment_conversions',
        ]
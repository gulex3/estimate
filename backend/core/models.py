from django.db import models

class Forecast(models.Model):
    """연간 재무 전망에 대한 단일 항목을 나타냅니다."""

    # 메타 정보
    calculation_date = models.DateField(help_text="산출 일자")
    recipient = models.CharField(max_length=100, help_text="수치 제공 받은 사람")
    memo = models.TextField(blank=True, help_text="예외, 제외 항목 메모")

    # 핵심 재무 수치 (단위: 예를 들어, 천 원)
    # 요구사항에 따라 이 필드들은 선택 사항입니다.
    order_intake = models.DecimalField(
        max_digits=15, decimal_places=2, null=True, blank=True, help_text="수주"
    )
    sales = models.DecimalField(
        max_digits=15, decimal_places=2, null=True, blank=True, help_text="매출"
    )
    variable_cost = models.DecimalField(
        max_digits=15, decimal_places=2, null=True, blank=True, help_text="변동비"
    )
    fixed_cost = models.DecimalField(
        max_digits=15, decimal_places=2, null=True, blank=True, help_text="고정비"
    )
    gross_profit = models.DecimalField(
        max_digits=15, decimal_places=2, null=True, blank=True, help_text="매출총이익"
    )
    operating_profit = models.DecimalField(
        max_digits=15, decimal_places=2, null=True, blank=True, help_text="영업이익"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.recipient}의 {self.calculation_date} 전망"

    class Meta:
        ordering = ['-calculation_date']

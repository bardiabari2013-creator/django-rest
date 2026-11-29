from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CaseReportForm

def report_case(request):
    if request.method == 'POST':
        form = CaseReportForm(request.POST)
        if form.is_valid():
            report = form.save()
            messages.success(
                request,
                f"Tip received for {report.school_name} "
                f"({report.get_threat_level_display()}). The ERPB will review it shortly."
            )
            return redirect('report_case')  # PRG pattern — avoids double-submit
    else:
        form = CaseReportForm()

    return render(request, 'reports/report_case.html', {'form': form})
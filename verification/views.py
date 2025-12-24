from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Citizen, VerificationLog

@login_required
def verify_nin(request):
    # 1. THE LEGAL GATEKEEPER
    # This checks if the user is a Superuser OR has been specifically granted 
    # the "Can use NIN Verification Portal" permission by the NCRA Admin.
# Check this line in your views.py
    if not (request.user.is_superuser or request.user.has_perm('verification.can_verify_nin')):
        return render(request, '403.html', status=403)

    query = request.GET.get('nin_search')
    result = None
    error = None

    # 2. THE SEARCH PROCESS
    if query:
        # We use a try-except block to handle cases where the NIN doesn't exist
        try:
            # Query the Citizen table in the MySQL database
            result = Citizen.objects.get(nin=query)
            
            # 3. THE COMPLIANCE AUDIT
            # The Law requires that we log WHO accessed WHICH data.
            # This creates a record in the VerificationLog table automatically.
            VerificationLog.objects.create(
                verifier=request.user,
                nin_queried=query,
                ip_address=request.META.get('REMOTE_ADDR')
            )
        except Citizen.DoesNotExist:
            # If the NIN is wrong, we show a friendly error on the frontend
            error = "NIN not found in the official NCRA database."
            
    return render(request, 'verify.html', {'result': result, 'error': error})
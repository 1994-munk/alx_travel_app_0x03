from rest_framework import viewsets
from .models import Listing, Booking
from .serializers import ListingSerializer, BookingSerializer

class ListingViewSet(viewsets.ModelViewSet):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    # ✅ perform_create() is called before saving a new booking
    def perform_create(self, serializer):
        """
        Attach the currently logged-in user to the booking
        before saving it.
        """
        serializer.save(user=self.request.user, created_at=timezone.now())

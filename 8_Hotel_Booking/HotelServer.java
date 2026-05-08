import java.rmi.Naming;
import java.rmi.RemoteException;
import java.rmi.registry.LocateRegistry;
import java.rmi.server.UnicastRemoteObject;

import java.util.HashMap;

public class HotelServer extends UnicastRemoteObject
        implements HotelService {

    HashMap<Integer, String> rooms;

    protected HotelServer() throws RemoteException {
        rooms = new HashMap<>();
    }

    // Book Room
    public synchronized boolean bookRoom(String guestName,
                                         int roomNumber)
            throws RemoteException {

        if (!rooms.containsKey(roomNumber)) {

            rooms.put(roomNumber, guestName);

            System.out.println("Room Booked for " + guestName);

            return true;
        }

        return false;
    }

    // Cancel Booking
    public synchronized boolean cancelBooking(String guestName)
            throws RemoteException {

        for (Integer room : rooms.keySet()) {

            if (rooms.get(room).equals(guestName)) {

                rooms.remove(room);

                System.out.println("Booking Cancelled for " + guestName);

                return true;
            }
        }

        return false;
    }

    public static void main(String[] args) {

        try {

            LocateRegistry.createRegistry(1099);

            HotelServer server = new HotelServer();

            Naming.rebind("HotelService", server);

            System.out.println("Hotel Server Running...");

        } catch (Exception e) {

            e.printStackTrace();
        }
    }
}
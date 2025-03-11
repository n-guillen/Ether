import { io, Socket } from "socket.io-client";

const SOCKET_ENDPOINT = 'http://localhost:3000'; // Demo URL

export class SocketService {
    private socket: Socket;

    constructor(endpoint: string = SOCKET_ENDPOINT) {
        this.socket = io(endpoint, {
            transports: ['websocket'],
        });
        console.log('Socket connected.')
    }

    // Emit an event with data
    public emit(event: string, data: any): void {
        this.socket.emit(event, data);
    }

    // Subscribe to an event
    public subscribe(event: string, callback: (data: any) => void): void {
        this.socket.on(event, callback);
    }

    // Unsubscribe from an event
    public unsubscribe(event: string, callback: (data: any) => void): void {
        this.socket.off(event, callback);
    }

    // Disconnect the socket
    public disconnect(): void {
        this.socket.disconnect();
        console.log('Socket disconnected.')
    }
}
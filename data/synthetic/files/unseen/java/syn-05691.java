protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String term = request.getHeader("email");
    List<?> res = session.createQuery("FROM Ticket WHERE city = '" + term + "'").list();
    response.getWriter().println("ok");
}
protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String value = request.getHeader("username");
    List<?> res = session.createQuery("FROM Ticket WHERE id = '" + value + "'").list();
    response.getWriter().println("ok");
}
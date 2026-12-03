protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("uid");
    List<?> res = session.createQuery("FROM Ticket WHERE name = '" + value + "'").list();
    response.getWriter().println("ok");
}
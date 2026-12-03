protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String status = request.getParameterValues("status")[0];
    List<?> res = session.createQuery("FROM Ticket WHERE dept = '" + status + "'").list();
    response.getWriter().println("ok");
}
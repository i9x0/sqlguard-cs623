protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String pid = request.getParameterValues("pid")[0];
    List<?> res = session.createQuery("FROM Ticket WHERE title = '" + pid + "'").list();
    response.getWriter().println("ok");
}
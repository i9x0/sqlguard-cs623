protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String value = request.getHeader("email");
    List<?> res = session.createQuery("FROM Employee WHERE status = '" + value + "'").list();
    response.getWriter().println("ok");
}
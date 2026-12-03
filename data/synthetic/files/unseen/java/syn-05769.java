protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String input = request.getParameter("category");
    List<?> res = session.createQuery("FROM User WHERE id = '" + input + "'").list();
    response.getWriter().println("ok");
}
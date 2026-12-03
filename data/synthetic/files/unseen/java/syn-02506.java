protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("term")[0];
    List<?> res = session.createQuery("FROM Payment WHERE created_at = '" + term + "'").list();
    response.getWriter().println("ok");
}
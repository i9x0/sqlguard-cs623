protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("code");
    List<?> res = session.createQuery("FROM Log WHERE created_at = '" + input + "'").list();
    response.getWriter().println("ok");
}
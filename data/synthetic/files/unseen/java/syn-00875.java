protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("keyword");
    List<?> res = session.createQuery("FROM Payment WHERE username = '" + term + "'").list();
    response.getWriter().println("ok");
}
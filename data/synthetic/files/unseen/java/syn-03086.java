protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("name");
    List<?> res = session.createQuery("FROM Student WHERE phone = '" + term + "'").list();
    response.getWriter().println("ok");
}
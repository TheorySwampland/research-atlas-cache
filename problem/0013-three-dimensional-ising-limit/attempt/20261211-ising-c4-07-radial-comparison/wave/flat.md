# 在同一高度截平两侧抛物线

使用[光滑乘子的转动法则](../commutator/power.md#结论) 和 [06 的固定零集结论 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md#一枚位置)及其共同前提。仍在伸缩不变概率的增广网内，$G(f)=\mu(f)$，$\kappa=G(x^2)$。这里保留两份同时变化的剖面。与 [02 的混合抛物线式](../../20261211-ising-c4-02-entropy/audit/mixed.md) 及[两个圆周模之差](../../20261211-ising-c4-02-entropy/audit/circle.md)的区别在于，以下给特定正则化的**配对极限**，不把两份完整抛物线各自放进转动图域。

## 配对

设 $u,v$ 在本端幂稿的内部测试族中，$J=MS$，$\varphi,\psi$ 为实光滑紧支函数，可允许在正半轴远端为常数。令 $\pi(0)=0,\ \pi'=\varphi\psi'$。对 $R>0$ 置
$$
        f_R(x)=\min(x^2,R^2),\qquad K_R=G(f_R).
$$
先将 $f_R$ 用光滑近似单位卷积，记为 $f_{R,\delta}$，其在无穷远为常数加紧支光滑函数。写 $K_{R,\delta}=G(f_{R,\delta})$，则
$$
 \boxed{\begin{split}
    \lim_{R\to\infty}\lim_{\delta\downarrow0}
        \langle\varphi(K_{R,\delta})u,J\psi(K_{R,\delta})v\rangle
       &=\langle u,(\varphi\psi-\pi)(\kappa)Jv\rangle
                         +\langle Ju,\pi(\kappa)v\rangle .
 \end{split}}                                                       \tag{1}
$$
内积左侧按幂稿的质量型反对偶解释。其中 $\pi$ 加常数不改变右端。取 $\phi=\varphi=\psi$ 时右端是两端 $J$ 配对的对称平均，乘子均为 $\phi^2(\kappa)$。若 $\varphi,\psi$ 的支撑有正距，则右侧为零。

**证明。** 先对任一允许的光滑剖面 $f$ 取 $K=G(f)$，记
$$
       B_f=G(x f'^2-2ff')+2G(f')G(f).
$$
平移 $f$ 一个常数不改变 $B_f$。幂稿 (1) 对 $\psi(K)$ 和 $\pi(K)$ 应用，第二式中 $\pi'$ 正好等于第一式的 $\psi'$ 乘 $\varphi$。相减得到
$$
 \begin{split}
 \langle\varphi(K)u,J\psi(K)v\rangle
     &=\langle u,(\varphi\psi-\pi)(K)Jv\rangle+\langle Ju,\pi(K)v\rangle\\
     &\qquad+\tfrac12\langle u,(\varphi'\psi')(K) B_f v\rangle .
 \end{split}                                                        \tag{2}
$$
固定 $R$，由 $\mu(\{\pm R\})=0$，可使光滑近似的 $f,f'$ 在各项中逐谱点收敛到 $f_R$ 及其几乎处处导数。此时位置因子只用于有界 $x$，故最后一项也可按有界收敛处理。由于
$$
           x f_R'(x)^2-2 f_R(x)f_R'(x)=0\quad (|x|\ne R)
$$
精确成立，只留 $2G(f_R')K_R$。由零质心，$G(f_R')=2G(x\mathbf1_{|x|<R})\to0$ 逐谱点。同时 $|G(f_R')|\le2\sqrt{K_R}$，所以乘 $(\varphi'\psi')(K_R)$ 后有一致上盖。其余项按 $K_R\uparrow\kappa$ 的有界函数演算取极限，证 (1)。

## 对一侧截平

也可取 $f_R(x)=\min(x_+^2,R^2)$，令 $\kappa_+=G(x_+^2)$。则 (1) 右侧将 $\kappa$ 换成 $\kappa_+$，另加
$$
           2\langle u,(\varphi'\psi')(\kappa_+)
                                \kappa_+G(x_+) v\rangle .
$$
证明相同，只是 $G(f_R')\to 2G(x_+)$。两侧同时用同一平顶高度时，质心使后一项消失。以上极限均没有断言可以直接改用任意形状的截断。尤其 $f_R=x^2\chi(x/R)$ 的过渡区一般留下 $O(R^3)$ 乘该区间的位置概率，不能仅用二阶矩扔掉。

## 两磁点的二阶测试

另用[端点配对 (1)](endpoint.md)。当 $y,z$ 在固定有界横窗，取一枚足够大的平顶，使 $f=x^2$ 于两端点的共同邻域。可先光滑截断为实光滑紧支，保持这个邻域上的函数不变。此时 $d_f=y+z$，$D_y f=-(z-y)$，$D_z f=z-y$。令
$$
        K_f(Y)=G_f-Y^2,\qquad Q_{y,z}(Y)=(Y-y)(z-Y).
$$
则 $\Delta_f=K_f(Y)-Q_{y,z}(Y)$。对固定这枚 $f$，有
$$
 \begin{split}
  \lim_{\epsilon\downarrow0}
    \langle (K_f(Y)-Q_{y,z}(Y))^2\psi,L\zeta_\epsilon\rangle
       &=-2\langle\psi,(z-y)^2\zeta\rangle,\\
  \lim_{\epsilon\downarrow0}
    \langle (K_f(Y)-Q_{y,z}(Y))^2\psi,J\zeta_\epsilon\rangle&=0 .
 \end{split}
$$
按端点稿的有限展开读取第一槽。这一对极限只用两端点邻域的剖面；$K_f(Y)$ 尚未直接换成未截断的 $\kappa$。第二式可由两端点权重抵消，单用它不能消掉内段的迹波。

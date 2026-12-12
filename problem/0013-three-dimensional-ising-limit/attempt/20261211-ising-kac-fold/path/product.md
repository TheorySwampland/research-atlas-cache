# 大推进的有序乘积及四次位置矩

在固定实际磁切线上使用[交换差与物理图范数 (1)](commute.md)和本端[大推进 (1)–(5)][boost]的候选输入。沿用其 $\tau=\sqrt2\epsilon$，$E_\epsilon=\tau B_\epsilon A B_\epsilon^*=b+\epsilon^2 a$，$u=B_\epsilon^*\psi$。取实光滑紧支面窗 $f,g,h,k$，另许常数。简记
$$
       T_f=\tau B_\epsilon L_f B_\epsilon^*,\quad
       G_f=\int f(0,y)\lambda(dy),\quad H_f=b G_f,\quad
       N_\epsilon=1+E_\epsilon .
$$
$T_f$ 随 $\epsilon$ 变动。$b$ 及所有 $G$ 在同一交换谱中。取常权一时 $T_1=E_\epsilon$，$H_1=b$。$\lambda$ 为光向位置概率。$b$ 的核上位置读数的约定不影响下式。

## 图收敛

若 $\psi$ 属于 $\operatorname{Dom} A^2$，则
$$
 \boxed{\quad
    T_f\psi\longrightarrow H_f\psi,\qquad
    E_\epsilon T_f\psi\longrightarrow b H_f\psi,\qquad
    T_g T_f\psi\longrightarrow H_g H_f\psi .
 \quad}                                                            \tag{1}
$$
均为真面二次空间强收敛。第三式在同一推进上取两份**有序**位置能量，中间不插入谱截断或逆能量。对 $\psi$ 在固定紧能带上，两权交换的误差为 $O_{f,g,\psi}(\tau^\eta)$。由 (1) 与内积连续性，对每个 $1\le j\le4$，
$$
      \lim_{\epsilon\to0}
           \langle\psi,T_{f_1}\cdots T_{f_j}\psi\rangle_{\rm form}
           =\langle b^{j/2}\psi,G_{f_1}\cdots G_{f_j} b^{j/2}\psi\rangle .
                                                                    \tag{2}
$$
左边按中间切开，每槽至多两次有序乘积，左槽倒序。两端向量可以不同。

证明先取 $\psi$ 在固定紧能带上。第一式即[本端大推进 (1)][boost]。$u$ 支在 $A\le C/\tau$。由[交换差 (1)](commute.md)，
$$
        \|E_\epsilon T_f\psi-T_f E_\epsilon\psi\|_2
                       \le C_{f,\psi}\tau^\eta,\qquad
                \|T_g T_f\psi-T_f T_g\psi\|_2\le C_{f,g,\psi}\tau^\eta .
$$
$E_\epsilon\psi=b\psi+\epsilon^2 a\psi$ 留在同一固定的 $A$ 能带，故给 (1) 第二式。为取有序乘积，注意
$$
 \boxed{\qquad
    T_g N_\epsilon^{-1}\ \longrightarrow\
        H_g(1+b)^{-1},\qquad
    N_\epsilon T_f N_\epsilon^{-2}\ \longrightarrow\
        H_f(1+b)^{-1}
                          \qquad\text{强收敛于整个二次空间}.
 \qquad}                                                            \tag{3}
$$
确实第一族一致有界，因为 $\tau L_g(1+\tau A)^{-1}$ 由[交换差 (1)](commute.md)一致有界。第二族亦然，因为同稿末节给 $\|A L_f(1+A)^{-2}\|<\infty$。在紧能带上 $(1+E_\epsilon)^{-j}$ 保带且强趋于 $(1+b)^{-j}$，故已经证明的前两式给 (3)，再用稠密性。现在
$$
       T_g T_f\psi
           =(T_g N_\epsilon^{-1})(N_\epsilon T_f N_\epsilon^{-2})
                                                     N_\epsilon^2\psi .
$$
对 $\psi\in\operatorname{Dom} A^2$，$N_\epsilon^2\psi\to(1+b)^2\psi$，于是 (3) 给两次乘积强收敛。取 $g=1$ 即第二式，第一式同理。

## 一份三次的正位置测度

用 $Y$ 表真面位置，$M$ 是任一固定正磁参考的能量测度。令 $u_f=\tau L_f u$。对任意有界连续 $h$，
$$
 \boxed{\quad
 \begin{split}
    \tau E_\pi\!\int h(Y)\overline{D_Yu_f}D_Yu_g\,M(dY)
        \longrightarrow
            \langle b^{3/2}\psi,G_f G_h G_g b^{3/2}\psi\rangle .
 \end{split}\quad}                                                  \tag{4}
$$
当 $h$ 光滑紧支或为一，这是 (2) 的三项。一般 $h$ 由 $f=g$ 时测度为正、紧支测试及总质量极限得到，最后极化。也可用 [05 归一位置的强极限 (1)][strong]及 (1) 的半阶图插值。左边的两个梯度都在对 $L$ 的输出求导。

## 两份位置和两次生成元

沿用[大推进 (2)][boost]的 $R_\epsilon,J_\epsilon$，允许将其中的 $u$ 换成 $u_f$，即
$$
 \begin{aligned}
    dR_\epsilon^f(Y,Z)
        &=\tau^2 E_\pi[|D_Z D_Yu_f|^2 M(dY)M(dZ)],\\
    dJ_\epsilon^f(Y,Z)
        &=\tau^2 E_\pi[k(Y,Z)|D_Yu_f-D_Zu_f|^2 M(dY)M(dZ)].
 \end{aligned}
$$
这里 $D_Z D_Yu_f$ 是联合型中的记录导数。对有界连续 $F$，令 $G_{(2)}(F)=\iint F((0,y),(0,z))\lambda(dy)\lambda(dz)$。则
$$
 \boxed{\begin{aligned}
     \int F\,d(R_\epsilon^f+J_\epsilon^f)
       &\longrightarrow
               \langle b^2\psi,G_f^2 G_{(2)}(F)b^2\psi\rangle ,\\
     \int F\,d J_\epsilon^f &\longrightarrow 0
                              &&\text{若 } F(Y,Y)=0 .
 \end{aligned}}                                                     \tag{5}
$$
两侧极化给 $f,g$ 的交叉式。把 $u_f$ 换成 $u$ 时只有两次取样，本式则给出四次。

为证明，先记录[本端大推进 (2)][boost]的连续性。若输入 $\phi_\epsilon$ 在 $\operatorname{Dom} A$，且对某 $\phi\in\operatorname{Dom} b$，
$$
     \phi_\epsilon\longrightarrow\phi,\qquad
             E_\epsilon\phi_\epsilon\longrightarrow b\phi ,
$$
则以 $B_\epsilon^*\phi_\epsilon$ 代 $u$ 时，该稿 (2) 仍以 $\phi$ 为右侧输入成立。确实将 $\phi$ 截到固定 $A\le R$ 得 $\phi_R$，于是
$$
   \lim_{\epsilon\to0}\|N_\epsilon(\phi_\epsilon-\phi_R)\|
                          =\|(1+b)(\phi-\phi_R)\|
                              \longrightarrow0\quad(R\to\infty).
$$
由[联合闭型 (1)–(2)][form]、有界势和梯度交织，任意 $\chi\in\operatorname{Dom}A$ 以 $w=B_\epsilon^*\chi$ 给出的两份测度总量至多
$$
               \tau^2(\|Aw\|^2+C\|A^{1/2}w\|^2)
                      \le C'\|N_\epsilon\chi\|^2 .
$$
所以测试的二次型可用 Cauchy 传递上面的图逼近。极限端用 $b\phi_R\to b\phi$。取 $\phi_\epsilon=T_f\psi$、$\phi=H_f\psi$，由 (1) 即得 (5)。这里无需假定 $H_f\psi$ 落在 $\operatorname{Dom}A$。

## 更长的乘积

(3) 还给出任意有限长度的 $T_g T_f N_\epsilon^{-2}$ 乘积的强极限，逐对替换为 $H_g H_f(1+b)^{-2}$。同样可在相邻两对之间插入任意强收敛的一致有界算子。这没有消去每对右侧的 $N_\epsilon^{-2}$。在不含任何逆能量的结论中，(1) 只给二次有序乘积，(2) 只给至多四次的型读数。

[boost]: ../mirror/boost.md
[strong]: ../../20261211-ising-c4-05/boost/strong.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md

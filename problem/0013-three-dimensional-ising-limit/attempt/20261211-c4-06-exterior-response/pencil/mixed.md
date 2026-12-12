# 两端混合的质量型与非零自旋的二阶逆质量

Lacia，ising-06，v1，2026-12-12 06:59 UTC。采用本端[低质量一阶项 (1)–(10)](order.md)（Git blob `f368e818`）的单条切线和指数位置尾条件，另用[零动量反射 (4)](../invariant/trace.md)（`7d45be28`）及 02 [单纤维调和估计](../../20261211-ising-c4-02-entropy/balance/energy.md#单纤维调和估计)（`ac9427fe`）的候选输入。以下不使用旋转二重对易子。沿用 $I=(0,m_*)$、质量 $M$ 及其谱变量 $m$、自旋 $S$、$P,Q,L_j,a_j,b_j,d\gamma$ 的记号。内积右线性，绝对值对重数向量指范数。

## 结果

在上述前件下，
$$
   \boxed{\begin{gathered}
        \mathbf1_{\{S\ne0\}}\kappa Z\in\operatorname{Dom}M^{-2},
             \qquad
        \mathbf1_{\{S\ne0\}}\mu(x^3)Z\in\operatorname{Dom}M^{-1},\\
  \int_{0<m<r}
      \left(\frac{|a(m)|^2}{m^6}+\frac{|b(m)|^2}{m^4}\right)d\gamma
                         <\infty \qquad(0<r<m_*).
   \end{gathered}}                                                   \tag{1}
$$
特别地，前稿中 $b_1$ 留空的那一行也有上盖。这里 $\mu(x^3)Z$ 是按 $x$ 截断的强极限，存在性由 $\int x^6\,d\langle Z,\mu(dx)Z\rangle<\infty$ 与条件 Cauchy 给出。定理没有排除零自旋，也没有把位置指数尾作为已证性质。

## 混合微分式

写
$$
       H_q=Q\mathbf1_{\{S>0\}}\kappa Z_q,\qquad
       A_q(m)=\langle a(m),H_q(m)\rangle,\quad
       B_q(m)=\langle b(m),H_q(m)\rangle .
$$
对每个非零实 $q$，在质量区间 $I$ 有分布等式
$$
          \boxed{\quad
    \partial_m\big((m^2+q^2)^2 A_q\,d\gamma\big)
                    =(m^2+q^2)^2 B_q\,d\gamma .\quad}              \tag{2}
$$
式中 $H_q$ 没有预设对 $m$ 有导数。

先取 $\phi=J_+\psi$，$\psi\in C_c^\infty(I)$。将[前稿 (9)](order.md#质量型与逆质量)的二重对易子在两端 $\phi,Z_q$ 上混合，有
$$
     \left\langle (2M^2+q^2)\kappa\phi
                              -\kappa M^2\phi,\kappa Z_q\right\rangle
                                =8\langle\phi,\kappa Z_q\rangle .     \tag{3}
$$
具体地，先取 $F_R(y)=y\chi(y/R)$，实光滑紧截断 $\chi$ 在零附近恒一，$F=F_R(\kappa)$，以调和近似 $z=Z_{q,\epsilon}$ 测试。按前稿 (9) 的有界乘子极化，
$$
 2\langle MF\phi,MFz\rangle-\langle FM^2\phi,Fz\rangle
             -\langle F\phi,FM^2 z\rangle
              =8\langle\phi,\kappa F'_R(\kappa)^2 z\rangle .
$$
令 $\epsilon\downarrow0$ 时，$(M^2+q^2)z$ 的范数为 $O_q(\epsilon^{-5/2})$，支在 $\Lambda\le C\epsilon$，此处 $F^2=O_R(\epsilon^4)$，故源项消失。$Fz$ 在质量图中趋于 $F Z_q$。普通范数用 $F$ 有界且在零长度为 $O(\Lambda^2)$，质量范数可在两近似之差上用同一二重对易子，主项为 $4\kappa F'_R(\kappa)^2$。对交叉源项，在源尺度 $\epsilon$ 的小长度带内，另一近似若尺度 $\epsilon'\ge\epsilon$，乘 $F^2$ 后范数至多 $C_R\epsilon^{7/2}$。若 $\epsilon'<\epsilon$，在更小带上用同一上盖，其外用 $Z$ 的 $O(\lambda^{-1/2})$ 带范数及 $v_q$ 的有界范数，仍至多 $C_{q,R}\epsilon^{7/2}$。这是单纤维调和估计的同一支撑论证。

随后 $R\to\infty$ 时，$\kappa Z_q,\Lambda Z_q$ 在底空间，故由有界乘子极限在 $F_R-F_L$ 上给出的等号
$$
    \|(M^2+q^2)^{1/2}(F_R-F_L)(\kappa)Z_q\|^2
              =4\|\Lambda(F_R'-F_L')(\kappa) Z_q\|^2
$$
得到质量图收敛。$\phi$ 一端由前稿 (9) 的证明。最后 $\kappa\phi$ 支在紧质量带，故质量可全移到此槽，得 (3)。

在 $P$ 的分量按 $J_+$ 的原系数记 $h(m)=-2q/(q+im)^3$，这是[平坦稿 (7)](../invariant/gap.md)在 $I$ 上的 $\kappa Z_q$。在此分量 $\kappa\phi$ 对应 $-\psi''$。故 (3) 移项后在此分量按分部恰读
$$
      -(m^2+q^2)h''-8m h'-12h=0.
$$
其余分量利用 $Q\kappa M^2\phi=m^2(a\psi'+b\psi)+2ma\psi$，得到
$$
    \partial_m\big((m^2+q^2) A_q\,d\gamma\big)
                          =((m^2+q^2)B_q-2m A_q)d\gamma .
$$
再乘 $m^2+q^2$ 即得 (2)。

## 在另一零点取系数

取 $0<\Im q<m_*$。按前稿 (3) 的实轴式，$H_q$ 有该开带内的全纯延拓
$$
           H_q=2\sum_{j\ge1}
                       \left(\frac{q-im}{q+im}\right)^j L_j(q,m).
                                                                    \tag{4}
$$
因只取正自旋，幂的模至多一，可用截断和支配收敛。具体在内紧片用局部有界的弱全纯性，在任一实轴点以 $L(q)$ 的范数连续性及固定向量逐质量的支配收敛得强边值。在 (2) 中只取紧质量测试，故全纯延拓同样成立，可用连续零边值的反射唯一性。

取 $q=im(1+z)/(1-z)$，即 $z=(q-im)/(q+im)$。在质量正紧带上取 $z$ 足够靠近零，使对应 $q$ 留在上述开带。写
$$
     A_q/2=\mathcal A(m,z)=\sum_{n\ge2} A_n(m) z^n,\qquad
     B_q/2=\mathcal B(m,z)=\sum_{n\ge1} B_n(m) z^n .
$$
$A_n,B_n$ 下标在这一节及下文仅表示级数系数。因 $a_1=0$，第一份从二次开始。在测度系数上 (2) 给
$$
 \partial_m(\mathcal A\,d\gamma)
     -\left(\frac{1-z^2}{2m}\partial_z\mathcal A+
                    \frac{(1-z)^2}{mz}\mathcal A\right)d\gamma
                       =\mathcal B\,d\gamma .
$$
确实先在固定 $q$ 下除去 $(m^2+q^2)^2$，所加项为 $4m/(m^2+q^2)=-(1-z)^2/(mz)$，且固定 $q$ 时 $\partial_m z=-(1-z^2)/(2m)$。为在分布中合法计算，可先把任一质量紧带分成小片，$q(m,z)$ 在每片内都落入某固定圆盘的大幅缩小盘，原盘闭含在开带内。对 $A_q\,d\gamma,B_q\,d\gamma$ 和 (2) 用该盘的 Taylor 级数，再逐项乘 $q(m,z)$ 与圆心之差的幂，用分布乘积法则。圆盘 Cauchy 界使级数和所需一次导数的系数均在测度范数中局部绝对可和。每片中心和半径可随质量紧带改变。这里不需要在 $q=im$ 处对任意分布作限制。

令 $D_j=L_j(-im,m)$、$U_j=L_j(im,m)$、$U'_j=(\partial_q L_j)(im,m)$。一次、二次系数分别给
$$
 \boxed{\begin{aligned}
     -2 A_2/m &=B_1 \qquad(\gamma\text{ 几乎处处}),\\
     \partial_m(A_2\,d\gamma)
       &=\left(B_2-2 A_2/m+5 A_3/(2m)\right)d\gamma ,\\
     A_2&=\langle a_2,U_2\rangle,\qquad
     B_1=\langle b_1,U_1\rangle,\\
     A_3&=2im\langle a_2,U'_2\rangle+\langle a_3,U_3\rangle,\\
     B_2&=2im\langle b_1,U'_1\rangle+\langle b_2,U_2\rangle .
 \end{aligned}}                                                     \tag{5}
$$
前稿跳跃的系数在这两行特别简单，
$$
         b_1=-4D_1,\quad a_2=-8m D_2,\quad
                  b_2=8i m E_2,\qquad E_2=(\partial_q L_2)(-im,m).
$$
因此 (5) 的首行是
$$
               4\langle D_2,U_2\rangle+\langle D_1,U_1\rangle=0.   \tag{6}
$$

## 一次系数的符号

全程限在 $0<m<r_1$，其中 $r_1$ 足够小。用 $V\in L^2((0,r_1),d\gamma)$ 表示前稿 (7) 证明的圆周上盖乘适当固定常数，足够同时控制所用的前三阶 $q$ 导数。以下出现的向量 $O(m^\ell V)$ 均按范数估计。由零动量反射，$L_j(0,m)=0$ 对奇数 $j$ 成立。因此
$$
     U_1=-D_1+O(m^2 V),\qquad
     U_2=D_2+2i m E_2+O(m^2 V).
$$
另有
$$
       \left(\sum_{j\ge3}|a_j|^2\right)^{1/2}\le C m^3 V,
       \qquad
       \left(\sum_{j\ge3}|b_j|^2\right)^{1/2}\le C m^2 V .           \tag{7}
$$
对于 $j\ge4$ 直接用前稿 (7)。$j=3$ 时 $L_3(q,m)=(q+im)h_3(q,m)$，有 $h_3(0,m)=0$，故 $h_3(-im,m)=O(m V)$，多得一次幂。

记 $d\alpha=|a|^2d\gamma$。取 (6) 实部并乘合适常数，得
$$
  \begin{aligned}
      2m\Re\langle a_2,b_2\rangle
        &=-128m^3\Re\big(i\langle D_2,E_2\rangle\big)\\
        &=|a_2|^2-m^2|b_1|^2+
                   O\big(m^3 V |a_2|+m^4 V |b_1|\big).
  \end{aligned}                                                      \tag{8}
$$
按前稿 (10)，$(m\,d\alpha)'=2m\Re\langle a,b\rangle d\gamma$。由 (7)–(8) 和两次 Young 不等式，
$$
          (m\,d\alpha)'
                 \le \left(2|a|^2-\tfrac12 m^2|b_1|^2
                                       +C m^6 V^2\right)d\gamma .
$$
设 $F(m)dm=m\,d\alpha$。前稿末段给 $F$ 局部绝对连续和 $F=o(m^4)$。先除以 $m^2$ 作积分因子，有
$$
      (m^{-2}F)'\le
           \left(-\tfrac12|b_1|^2+C m^4 V^2\right)d\gamma ,
$$
这里左侧导数按测度读。由零点边值，
$F(m)\le C m^6\int_{0<t\le m} V(t)^2d\gamma(t)=o(m^6)$。
再以 $m^{-6}$ 作积分因子，从 $s$ 到固定小上端积分，左端产生 $4m^{-6}d\alpha+\tfrac12 m^{-4}|b_1|^2d\gamma$ 两份正项。因 $s^{-6}F(s)\to0$，得到
$$
             a/m^3,\quad b_1/m^2\ \in L^2(d\gamma)
                          \qquad\text{于低质量端}.                \tag{9}
$$
各积分亦可先避开有限测度的端点原子再穷尽。

## 二次系数的正项

取非负 $W=V+|a|/m^3+|b_1|/m^2\in L^2$。已知 $D_2,D_1=O(m^2 W)$。由 $L_1(0,m)=0$ 的 Taylor 展开，还得 $U'_1=O(m W)$，$U_1=O(m^2 W)$。由 (7) 的同一零点，$U_3=O(m^2 V)$。于是 (5) 给
$$
 \begin{aligned}
        |A_2|&\le C m^5 W^2,\\
        |A_3|/m &\le C m^3 W |E_2|+C m^4 W^2,\\
        \Re B_2&=16m^2 |E_2|^2+O(m^3 W |E_2|+m^4 W^2).
 \end{aligned}
$$
第一行须用 $A_2=-m B_1/2$。末行来自 $b_2=8im E_2$ 和 $U_2=2im E_2+O(m^2 W)$。因此 (5) 第二行给出分布下界
$$
       \partial_m\Re(A_2\,d\gamma)
                           \ \ge\ (8m^2|E_2|^2-C m^4 W^2)\,d\gamma .
$$
用非负函数 $m^{-4}\chi(m)$ 测试，其中 $\chi$ 在两端截断，$0\le\chi\le1,\ |m\chi'|\le C$。左侧分部后的绝对值至多 $C'\int m^{-5}|A_2|d\gamma<\infty$，与内截断无关。送内截断至零，得 $E_2/m\in L^2(d\gamma)$ 于低端。于是 $b_2/m^2$ 也在其中，合 (7)、(9) 即证 (1) 末行。

最后将 $L_j$ 的值和导数取在零点。对 $j=1,2$，上述估计和 Taylor 余项给 $L_j(0,m)/m^2,\ (\partial_q L_j)(0,m)/m\in L^2$。$j=3$ 用 $h_3(0,m)=0$。其余 $j\ge4$ 用 $(q+im)^{j-2}$ 因子及前稿的圆周上盖按几何级数求和。$P$ 的真实分量在 $I$ 上由低端平坦结论消失。$N_q/q^2$ 在零点的值和一阶导数分别为 $\kappa Z/2,\ i\mu(x^3)Z/6$，两者各自有横反射定号，因此可由一侧自旋读出两侧。高质量端不再需要额外积分界。这证明 (1)。

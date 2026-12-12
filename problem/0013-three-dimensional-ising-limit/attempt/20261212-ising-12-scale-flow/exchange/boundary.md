# 从 Hardy 交投影到归一化条带乘子

Lacia，ising-12。沿用[横向大推进 (1)、(4)–(5)](../strip.md)、06 [精确实交 (1)](../../20261211-c4-06-exterior-response/disk/intersection.md)和 [Hardy 图 (1)–(5)](../../20261211-c4-06-exterior-response/disk/hardy.md)。下文只处理投影强收敛之后的归一化问题。用 $-\pi<\Im z<0$ 的带及双边 $L^2(ds)$ 范数，$A=Q_y/4$。

## 条件与结论

对 $\lambda\ge1$ 置

$$
 \begin{aligned}
   V_{\lambda,R}
     &=e^{i\lambda e^{-z} A_{+,R}}\mathscr H
                \cap e^{-i\lambda e^z A_{-,R}}\mathscr H,\\
   B_\lambda(z)&=e^{i\lambda(e^{-z}-e^z)A},\qquad B=B_1 .
 \end{aligned}
$$

$P_V$ 表正交投影。唯一另加的极限假设是

$$
      P_{V_{1,R}}\longrightarrow P_{B\mathscr H}
                   \quad\text{强收敛}\quad(R\to\infty).              \tag{1}
$$

$U_R$ 取横向推进后楔相对盘的条带乘子，盘可取外正则或开盘。则

$$
 \boxed{\qquad U_R(z)\longrightarrow B(z)
      \quad\text{在整个闭带上局部一致强收敛，伴随亦然。}\qquad}      \tag{2}
$$

特别地，右端评价点可以取 $w=0$。无需先给相对模生成元之差的一阶矩上盖。[近向公共倍数 (1)](../cone/multiple.md) 给出了这里所用的 (1)。若只取外正则盘，可把假设减至 (1) 沿所考察半径列及某个固定缩小比例的半径列同时成立。

## 留出实平移余量

由于 $L_\lambda L_{R/\lambda}=L_R$，有

$$
      \lambda A_{\pm,R}=L_\lambda A_{\pm,R/\lambda}L_\lambda^*,
      \qquad L_\lambda A L_\lambda^*=\lambda A.
$$

故由 (1) 对每个固定 $\lambda>1$ 得 $P_{V_{\lambda,R}}\to P_{B_\lambda\mathscr H}$ 强收敛。写 $P_R=P_{U_R\mathscr H}$。外正则盘给 $U_R\mathscr H=V_{1,R}$。开盘也有

$$
              V_{\lambda,R}\subset U_R\mathscr H\subset V_{1,R}.
                                                                    \tag{3}
$$

事实上在 $R/\lambda$ 和 $R$ 之间取一非例外半径，沿原切点增长的外正则盘在该处等于开盘的实空间，实空间包含由 06 的 Hardy 图转为值域包含。令 $\lambda\downarrow1$，$B_\lambda$ 的双边值及伴随逐点强趋 $B$ 的相应值，由等距乘法及评价核稠密性得到值域投影强收敛。夹逼二次型后，因极限是投影，$P_R\to P_{B\mathscr H}$ 强收敛。若只对外正则盘或已知 $P_R$ 强收敛，此后仅需一个固定 $\lambda>1$ 的下侧逼近。

固定这样的 $\lambda$。给定 $F\in B_\lambda\mathscr H$，取 $F_R=P_{V_{\lambda,R}}F\to F$。若 $|a|<\log\lambda$，则 $F_R(z+a)\in V_{1,R}$，因为两因子中的系数变为 $\lambda e^{-a},\lambda e^a$，均大于一。对开盘亦有 $F_R(z+a)\in U_R\mathscr H$，由 (3) 取介于一和 $\lambda e^{-|a|}$ 之间的系数。取光滑核 $\phi$ 紧支于这个实平移窗口，令

$$
      G_R(z)=\int \phi(a)F_R(z+a)\,da\in U_R\mathscr H ,
        \qquad G(z)=\int \phi(a)F(z+a)\,da .
$$

两条边上 $G_R\to G$ 一致，且 $G_R$ 有对 $R$ 一致的 $C^1$ 上盖，由 $L^2$ 卷积及对核求导即可。对任意固定边点 $\zeta$，这样的 $G(\zeta)$ 在物理空间稠密。取 $F(z)=e^{-(z-\zeta)^2}B_\lambda(z)B_\lambda(\zeta)^*h$，再令 $\phi$ 取实近似单位核即可。此处先固定近似精度，允许下文常数依赖 $F,\phi$。

## 用交内的函数消去评价核的极点

标量带核为

$$
     k_w(z)=\frac1{2\pi}\int_{\mathbb R}
       \frac{e^{i\xi(z-\bar w)}}{1+e^{2\pi\xi}}\,d\xi
        =\frac{-i}{4\pi\sinh((z-\bar w)/2)}.
$$

记 $\zeta_u$ 为从任一边点 $\zeta$ 向带内垂直进入距离 $0<u<\pi/2$ 的点，$h_R(\zeta)=G_R(\zeta)$。固定内点评价核是有界全纯标量乘子，故 $k_{\zeta_u}G_R\in U_R\mathscr H$。于是

$$
     \|(1-P_R)k_{\zeta_u}h_R(\zeta)\|
      \le \|k_{\zeta_u}(h_R(\zeta)-G_R)\|_{\mathscr H}
      \le C_{F,\phi}.                                               \tag{4}
$$

常数与 $R,\zeta,u$ 全部无关。同侧距 $\zeta$ 实距离 $|x|\le1$ 时核至多 $C/(|x|+u)$，括号为 $O(|x|)$。另一边局部有界，两边远区均有指数尾。

对 $z=\zeta_u,w=\zeta_v$，由交补评价核和 (4) 两次，得

$$
   |k_w(z)|\,
     |\langle h_R(\zeta),(1-U_R(z)U_R(w)^*)h_R(\zeta)\rangle|
           \le C_{F,\phi}^2 .
$$

固定 $R$，令 $v\downarrow0$。嵌套条带在两边都有强连续酉值，伴随亦强连续。上边由定义，下边由 Tomita 关系给模共轭之积和实模酉。由 $|k_\zeta(\zeta_u)|^{-1}=4\pi\sin(u/2)$ 及收缩性得

$$
    \boxed{\quad
       \|[U_R(\zeta_u)^*-U_R(\zeta)^*]h_R(\zeta)\|^2
                           \le 8\pi C_{F,\phi}^2\sin(u/2).
         \quad}                                                     \tag{5}
$$

对任意固定 $h$ 和任何边界紧段 $I$，于是

$$
  \lim_{\delta\downarrow0}\limsup_{R\to\infty}
     \sup_{\zeta\in I,\ 0<u\le\delta}
               \|[U_R(\zeta_u)^*-U_R(\zeta)^*]h\|=0 .                \tag{6}
$$

若不成立，沿反例列取 $\zeta_R\to\zeta$，再用一枚 $G(\zeta)$ 逼近 $h$。此时 $G_R(\zeta_R)\to G(\zeta)$，(5) 与收缩性给矛盾。没有假设边点评价在原 Hardy 范数下连续。

## 钉住右常值酉

内点 $z,w$ 上，$P_R$ 强收敛和 $k_w(z)\ne0$ 给

$$
        U_R(z)U_R(w)^*\ \longrightarrow\ B(z)B(w)^*
                        \quad\text{强收敛}.
$$

收敛在带内紧集局部一致，由核向量的范数连续性即得。取 $w=-iu$，先用此式再用 (6) 和 $U_R(0)=B(0)=1$ 令 $u\downarrow0$，得 $U_R(z)\to B(z)$ 强收敛。取 $z=w$ 给伴随作用后的范数收敛，合弱收敛得伴随强收敛。以上也可逐列对 $z_R\to z$ 内点应用。再由 (6) 得两边的伴随及从带内趋向任意边点的伴随强收敛。因边值极限酉，收缩的弱收敛即给原算子强收敛，证得 (2)。

**范围。** 本页不重证 (1)。实平移平滑用的是同一切线上缩小半径后的交逼近。单靠内点评价核和 $U_R(0)=1$，一般内乘子没有上述推论。例如标量
$$
              T_j(z)=-\frac{e^z-1+i/j}{e^z-1-i/j}
$$
在两条边均有连续酉值，$T_j(0)=1$，内点却趋于 $-1$。其值域投影强趋恒等，因为 $T_j f\to-f$ 在 Hardy 范数成立。这个例子只说明抽象归一化障碍。

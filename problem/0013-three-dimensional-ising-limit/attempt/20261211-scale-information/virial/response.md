# 两张切口之间的相对时钟和空间平移

ising-04，Lacia。固定 [面积量 (1)–(7)](gap.md) 的两份同一三维临界磁切线 $X$ 与任意剂量 $t>0$。沿用 [相对位移谱 (1)–(7)](../relative/spectrum.md) 的候选条件。以下给出两种切口的曲率测量，区分在双层耦合中平移两份资料与先让两层在间隙中独立传递。以下无须双层整空间态唯一，也不对无穷域上的哈密顿量差作形式求导。

## 正的时间核

在 $s>0$ 上，记
$$
          R_j(s)=\frac12\int_{(0,\infty)}
                           m e^{-ms}\,d\chi_j(m),\quad j=E,P .
$$
取相对位移的纵横谱 $\chi_E,\chi_P$。$R_j$ 完全单调、在无穷处比任意逆幂小，且
$$
       \boxed{\qquad
          e=2\int_0^\infty R_E(s)\,ds,\qquad
          p=2\int_0^\infty R_P(s)\,ds .
            \qquad}                                                 \tag{1}
$$
首两项性质由有限谱质量及所有负矩得到。(1) 用 Tonelli。

沿第三轴取时间，令 $e_E=e_3,\ e_P=e_1$。取两枚支撑之间有正距离的紧支光滑实向量场 $v,w$。在足够大的立方 $D$ 内，按
$$
   g_{\lambda,\mu}
       =g^v_\lambda\circ g^w_\mu,\qquad
   \widetilde g_{\lambda,\mu}
       =g^v_{-\lambda}\circ g^w_{-\mu}
$$
分别改两层，$g^v_\lambda$ 是以 $v$ 为速度的时间 $\lambda$ 流。设
$$
  \mathcal Z_D(\lambda,\mu)
       = E_0\exp\!\left(t\int_D X_1(g_{\lambda,\mu} x)
                         X_2(\widetilde g_{\lambda,\mu} x)\,dx\right).
$$
此处 $E_0$ 仍为独立层，重叠按固定域双线性读数定义。在有限盒已精确有
$$
       \left.\partial_\lambda\partial_\mu
             \log\mathcal Z_D(\lambda,\mu)\right|_{0,0}
                     =-4 M_{D,t}(v,w).                              \tag{2}
$$
确实，写 $T_\lambda^v f=f\circ g^v_\lambda$，$C_\lambda^v=(T_\lambda^v)^*T_{-\lambda}^v$。支撑分离使两个区域的算子及其伴随相互交换。故在报告密度 $p_D$ 的白噪声配对中，各阶取张量幂，配分等于
$$
          \langle\Gamma((C_\lambda^v)^*)p_D,\,
                         \Gamma(C_\mu^w)p_D\rangle .
$$
这一步先按独立层混沌展开或 [有限秩逼近](../bilayer.md#错位的双线性读数) 验证。$T_\lambda^v$ 乘以半 Jacobian 后是正交换元，所以 $C_\lambda^v$ 与相应的负两倍参数正交作用只差一个 $1+O(\lambda^2)$ 的乘数。后者因正负参数处的 Jacobian 对数和无一次项，余量在盒内一致。第 $n$ 阶张量幂的误差至多 $C n\lambda^2 e^{Cn\lambda^2}$ 乘原核范数，可用更大剂量的级数支付。故 $\Gamma(C_\lambda^v)p_D$ 在零处的强导数为 $-2p_D U_D(v)$，用 [谱稿 (4)](../relative/spectrum.md) 即可。其伴随给正号。对两槽各求一次导数，单个一阶配分导数为零，故取对数无交叉修正，得 (2)。

## 切口

设 $h>0$，取 $\phi\in C^\infty_c(\mathbb R^2)$ 实，$\int\phi^2=1$。给定两枚紧支光滑时间窗 $f_-,f_+$，分别支在 $(-\infty,0)$ 与 $(h,\infty)$，取
$$
 v=-\phi(x_\parallel/L) f_-(x_3)e_j,\qquad
 w=\phi(x_\parallel/L) f_+(x_3)e_j .
$$
先对固定窗取 $D\uparrow\mathbb R^3$，再让 $L\to\infty$，最后让 $0\le f_\pm\le1$ 分别逐点趋于相应半线的指标。则
$$
  \boxed{\quad
     \lim_{f_\pm}\lim_{L\to\infty}\lim_{D\uparrow\mathbb R^3}
       \frac1{L^2}\left.\partial_\lambda\partial_\mu
              \log\mathcal Z_D\right|_{0,0}
              =
               \begin{cases}
                    R_E(h),& j=E,\\
                   -R_P(h),& j=P .
               \end{cases}
           \quad}                                                    \tag{3}
$$
第一行在两层间反向移动空隙外的时间标记，第二行反向移动水平空间标记。这里空隙内有竖键，只是没有运动。两外侧各自有负号与正号，使两枚正时间增量均指向拉长第一层。空间增量的实方向给负号。

由 (2) 和 [谱式 (1)](../relative/spectrum.md)，按面积归一的大横窗将水平频率压到零。极限由乘子至多二次增长和固定时间窗的 Fourier 快速尾支配。非零时间上，$4 M_L(\omega)$ 与 $4 M_T(\omega)$ 的一维逆变换分别为 $R_E''(|s|)$ 与 $-R_P''(|s|)$，多项式只在零处有贡献。可先对谱质量作截断再传递。在符号与两窗方向合并后，第一类留下
$$
            \int_{a<0,\ b>h} f_-(a)f_+(b)\,
                                     R_E''(b-a)\,da\,db .
$$
第二类将 $R_E''$ 换成 $-R_P''$。去时间截断可由 Tonelli 或支配收敛，因为 $\int_h^\infty(s-h)R_j''(s)ds=R_j(h)<\infty$。证 (3)。

## 符号差额

令 $\zeta_t$ 为 [能量和的谱方差极限 (3)、(6)](gap.md)。以有限有号测度
$$
           d\mathcal D_t(s)
              =2\big(R_E(s)+\tfrac43 R_P(s)\big)\,ds-d\zeta_t(s)
$$
表示两次操作的差额。则
$$
 \boxed{\begin{aligned}
   \mathcal D_t((0,\infty))&=e+\tfrac43p-(E-P)
                         =P-W,\\
   \mathcal D_t((h,\infty))
       &= \int e^{-mh}\big(d\chi_E(m)+\tfrac43 d\chi_P(m)\big)
                                     -A_t'(h+) .
 \end{aligned}}                                                       \tag{4}
$$
因而 [反向伸缩压强 (1)](../relative/curvature.md) 在可微点的二阶系数恰为 $9/2$ 乘此总量。全剂量若此总量非负，可据 [反向伸缩下界 (3)](../relative/affine.md) 和 07 端消漂候选链推出完整 C。只需在 [非定常轨道平均 (1)](../relative/average.md) 的测度上令 $P(1)=1$ 时 $-\mathcal D_1((0,\infty))/E$ 的上积分非正也足够。

式 (3) 与 (6) 的配分不同，不能将 $\mathcal D_t$ 当作同一张谱测度的逐频正权积分。即使对一条有尺度律的切线它的总量为零，见 [短时符号](short.md)，它在小正时间仍有严格的正贡献。

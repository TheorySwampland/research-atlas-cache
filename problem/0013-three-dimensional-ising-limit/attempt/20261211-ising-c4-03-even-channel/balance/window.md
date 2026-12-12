# 单个相对长度窗的实热判据

本端 ising-03，Lacia。2026-12-12 UTC。取[单热判据 (1)–(3)](criterion.md)、[实热波 (1)–(10)](thermal.md)及各自候选前提。仍在题定模型的单枚实际磁切线 $X$、内菱形增广网内，$\rho_X$ 为单磁质量测度，$\Lambda^2=\kappa$，$H=M^2$。令
$$
    G_{r,X}=J_X[e^{-r m^2}],\qquad N_X(r)=\|G_{r,X}\|^2,\qquad
    U_X(a)=\lim_{r\to\infty}\|e^{\kappa/(4(r+a))}G_{r,X}\|^2 .
$$
$K_X$ 表轴二点，$K_X(1)=1$。只在不混淆时去掉切线下标。

## 窗口结论

有正半轴上的非负局部有限测度 $\nu_X\ll dm$，$U_X(a)=\int e^{-2a m^2}d\nu_X(m)$。对任意两个固定数 $0<c<d<\infty$，
$$
 \boxed{\qquad
      \nu_X((c,d))=
        \lim_{r\to\infty}
          \|\mathbf1_{\{2cr<\Lambda<2dr\}}e^{\kappa/(4r)} G_{r,X}\|^2 .
          \qquad}                                                   \tag{1}
$$
指数只作用在有限谱窗内。**完整 Comparator C 的充分条件**是预先固定任意一对这样的 $c,d$，对每枚实际切线仅要求
$$
                  \nu_X((c,d))\ge\rho_X((c,d)).
                                                                    \tag{2}
$$
两个端点都不取磁质量原子。尚未证明 (2)。

还有单个固定热时的矩区间版本。令
$$
        b_j(Y)=\frac{\|\Lambda_Y^j G_{1,Y}\|^2}{2^j j!},\qquad
        h_j(Y)=\frac{\|(2M_Y)^jG_{1,Y}\|^2}{2^j j!}.
$$
若 C 失败，则对每个指定的 $L>1$，存在某个 $X$ 及 $\epsilon>0$，在所有充分大的整数 $n$ 上，取 $Y_n=\sigma_{(\log n)/2}X$ 有
$$
       \boxed{\quad
           \sum_{n\le j<Ln} b_j(Y_n)
                    \le (1-\epsilon)\sum_{n\le j<Ln} h_j(Y_n).
              \quad}                                                \tag{3}
$$
系数是同一枚 $G_{1,Y_n}$ 的两套谱矩。没有要求从不同的切线分别取得各阶矩。

## 固定切线的局部极限

记 $W_{a,X}(z)$ 为实热波稿 (6) 的向量。对 $a'>a>0$，
$$
        W_{a',X}(z)=e^{-(a'-a)H} W_{a,X}(z).
$$
正轴先用该稿 (8) 与模群对质量的伸缩验证，再用解析唯一性。于是
$$
     d\nu_X(m)=e^{2a m^2}
             \langle W_{a,X}(i),\mathbf1_{dm}(M)W_{a,X}(i)\rangle
$$
不依赖 $a$。$W_{a,X}(i)$ 属于标准部分，且无零质量分量。后一点因正实轴边值 $e^{i\log b\,D}E G_{a/b^2,X}$ 都无零质量分量，故投到零质量后的全纯函数恒零。标准部分正质量谱对 $dm$ 绝对连续，由[高斯压力稿末段](../support/gaussian.md#有限极限排除奇异质量)的伸缩谱论证即可，那里最后一步只需真实模伸缩在此部分存在。故 $\nu_X$ 无原子，且由实热波稿 (6) 得所需 Laplace 表示。

将 $G_{r,X}$ 的长度谱测度乘 $e^{\Lambda^2/(2r)}$ 再按 $\Lambda/(2r)$ 推前，记为 $P_r$。这是局部有限测度。对 $a>0$，$r>a$，
$$
    \int e^{-2a m^2}\,dP_r(m)
       =\|e^{\kappa/(4(r+a_r))}G_{r,X}\|^2,\qquad
               a_r=\frac{a}{1-a/r}\longrightarrow a .
$$
按 $a_r$ 的单调性，用两个固定参数夹住，极限为 $U_X(a)$，因其在 $a>0$ 连续。故 $P_r$ 在 $[0,\infty)$ 上局部弱收敛到 $\nu_X$。具体先乘固定高斯权，质量有界，由半参数控制无穷尾，再用 $e^{-2m^2}$ 的多项式取得有限测度的唯一性。去权后在有限窗内取极限得 (1)。

## 把任意一个窗磨宽

对 $R>0$，记 $Y_R=\sigma_{\log R}X$，$q_R=R K_X(R)$。单位换元给
$$
  \begin{aligned}
      \rho_{Y_R}&=q_R^{-1}(m\mapsto Rm)_*\rho_X,\\
      \nu_{Y_R}&=q_R^{-1}(m\mapsto Rm)_*\nu_X .
  \end{aligned}                                                      \tag{4}
$$
第一式由磁二点 Laplace 表示。具体内部的 $G_{t,Y_R}$ 搬回 $X$ 后为 $q_R^{-1/2} G_{R^2t,X}$，而 $\Lambda_{Y_R}$ 搬回为 $\Lambda_X/R$，见[高斯压力稿的换元](../support/gaussian.md#回到单点)。因而 $U_{Y_R}(a)=q_R^{-1}U_X(R^2 a)$，第二式由唯一性得到。

若对所有切线有 (2)，由 (4) 对任一 $h>0$ 即得
$\nu_X((ch,dh))\ge\rho_X((ch,dh))$。在 $h$ 上乘 $e^{-2a h^2}dh/h$ 后积分，Tonelli 及 $t=m/h$ 给
$$
     \widetilde U_X(a):=\int_c^d U_X(a/t^2)\frac{dt}t
        \ \ge\
     \widetilde N_X(a):=\int_c^d N_X(a/t^2)\frac{dt}t .
                                                                    \tag{5}
$$
关键是所用的 $h$ 权只在每个单独谱点的有限对数段上积分，不要求 $\rho_X$ 在任何窄带内有共同正下界。

对向量
$$
       \widetilde W_a(z)
        =[\,t\mapsto W_{a/t^2,X}(z)\,]
                     \in L^2((c,d),dt/t;E\mathscr K)
$$
使用[单热判据 (3)](criterion.md#单切线严格上盖)的 Jensen 论证，各处 $U,N$ 换成带波浪线的量。全纯性、实边界和增长同样成立，因 $a/t^2$ 在正紧段，实热波稿的上盖在这段一致。所得上盖在非固定切线上仍严格。确实等号要求 $\widetilde W_a(b)$ 在每个 $b>0$ 与 $\widetilde W_a(1)$ 共线，且 $\|\widetilde W_a(b)\|^2=\widetilde N_X(a/b^2)$。对可数正有理 $b$ 同时取 $t$ 的一个满测集，范数等号因各积分差非负而给逐点等号。任一这样的 $t$ 上由连续性放开 $b$，正好得到单热判据取等证明所用的全部共线与范数条件。因此 $X$ 为固定点。

最后 $\log\widetilde N_X(a e^{-2x})$ 沿流仍只作平移加常数，正阶导数的一致上盖和紧段连续性从原高斯传来，因 $t$ 有固定正上下界且各阶沿流导数相对原正函数有界。故按[单热判据末节](criterion.md#回归只测二点量)，(5) 即排除非固定切线，得到 C。

## 取长度矩区间

记 $r=R^2$。有如下两个在 $[0,\infty)$ 上的局部弱极限，
$$
   q_R\sum_{j\ge0} b_j(Y_R)\,\delta_{\sqrt{j/(2r)}}
               \longrightarrow \nu_X,\qquad
   q_R\sum_{j\ge0} h_j(Y_R)\,\delta_{\sqrt{j/(2r)}}
               \longrightarrow \rho_X .
                                                                    \tag{6}
$$
事实上取 $p=e^{-a/r}$，两份 $e^{-2a m^2}$ 积分分别为
$$
    \|e^{p\kappa/(4r)}G_{r,X}\|^2,\qquad
                        N_X(r(1-p)).
$$
只须用 (4) 的向量换元及正指数级数。第一式的有效参数 $r(p^{-1}-1)\to a$，第二式 $r(1-p)\to a$。按证明 (1) 的同一夹逼及有限测度唯一性即得 (6)。

若 C 失败，选 $c=1/\sqrt2$，$d=\sqrt{L/2}$。由 (2) 的逆否结论，有一枚 $X$ 满足 $\nu_X((c,d))<\rho_X((c,d))$。在 (6) 取 $R=\sqrt n$，窗取 $[c,d)$。第一份因无端点原子按通常极限，第二份下极限不小于开窗的质量。用严格缺口选定 $\epsilon>0$ 得 (3)。未从 (3) 推断对该枚 $Y_n$ 的每个单独阶数均有缺口。

**版本。** 单热判据、实热波和高斯压力的 Git blob 依次为 5e6d5940d7c0、52391cfc96b9、ae0c40444aaf。结论依赖端点回归及固定集选择的全部上游。

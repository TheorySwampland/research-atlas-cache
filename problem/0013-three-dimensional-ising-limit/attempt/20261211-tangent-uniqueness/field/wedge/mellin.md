# 大角频带内还要有较小的伸缩频率

接[指定角频带 (1)–(5)](band.md)及全部候选输入。本页把右端的保留区在第二坐标上收窄，给出一条同时约束角频率和伸缩频率的下盖。这里的伸缩作用于回归平均后的单点能量向量。

## 联合谱

仍写 $D(p)=(D_X(p))_X$。只取这些向量张成的二次闭包。由同时转动和换单位，以下两个作用是对易的酉群，
$$
       {\sf R}_u D(p)=D(U_u p),\qquad
       {\sf S}_t D(p)=e^{-t/2}D(e^t p).
$$
它们强连续。逐条切线的连续性和平均范数局部有界先给弱连续性，可用有限测度片上的有界测试并作二次逼近。再用范数恒定。取 $D(-e_2)$ 的联合谱测度 $\mu$ 于 $(j,\lambda)\in\mathbb Z\times\mathbb R$，约定两个作用乘 $e^{iju},e^{i\lambda t}$。于是 $\mu(\{j\}\times\mathbb R)=b_j$，且在该循环表示中
$$
        D(-p)\longleftrightarrow
          |p|^{1/2}\exp\big(ij\varphi+i\lambda\log|p|\big),
               \qquad p=|p| U_\varphi e_2 .
$$

若 C 失败，对每个非空有界开区间 $S\Subset(0,\infty)$，
$0<a<3/2-2\beta$，$c>0$ 和 $\eta>0$，均有
$$
 \boxed{\qquad
    \lim_{R\to\infty}R^{4\beta-1+\eta}
            \mu\{j/R\in S,\ |\lambda|\le c R^{1-a}\}=\infty .
 \qquad}                                                            \tag{1}
$$
未排除 $\lambda$ 有界时的大角频率。这里只给出 C 失败所需的谱集中。

## 同时收窄

取 $L=R^{-a}$，$H=R^{-1+\delta}$，$0<\delta$ 充分小。用[角频带稿 (3)](band.md#选择三片)中的一维第一坐标区间及稍大的固定余量。原第二坐标改成宽度 $c_0 L$，$c_0$ 可依赖 $c$ 取充分小。具体取
$$
 \begin{aligned}
  g_R(x)&=\chi_1(x_1)G(x_2/L)e^{iR x_2},
                         &f_R(t,x)&=R\psi(Rt)g_R(x),\\
  H_R(y,z)&=a_1(y_1,z_1)B(y_2/L,z_2/L)
                            e^{-iR y_2} b(R(z_2-y_2)),
                         &P_R&=(\xi_0\otimes\xi_0)(H_R).
 \end{aligned}
$$
$G,B$ 取实光滑紧支窗，每个坐标支在 $(-c_0,c_0)$，且 $\int G(v)B(v,v)\,dv>0$。$b,\psi$ 以及第一坐标的窗依窄条稿选择。则在某个有限正测度集 $E$ 上，逐 $X$ 有
$$
 \begin{aligned}
      \|P_R\|_2&\le C \sqrt L R^{2\beta-5/2},\\
      \frac{R^2}{L} E_X[Q_{X,n}(f_R)P_R]&\longrightarrow
                               C_X,\qquad |C_X|\ge c_1>0,\\
      E_X[Q_{X,n_H}(f_R)P_R]&=O_N(R^{-N}).
 \end{aligned}                                                       \tag{2}
$$
给出对[换面窄条 (2)–(5)](aperture.md)的调整。按 t16w [窄条平方界 (3)](../../../20261211-conformal-locality/shellflux/strip.md)，对 $H_R$ 用
$$
       |\widehat H_R(p,q)|\le C_N (L/R)
       (1+|p_1|+|q_1|+L|p_2+q_2+R|+|q_2|/R)^{-N}.
$$
令 $\gamma_0=2-2\beta$。在 $|p_2+q_2+R|\le R/2$，对 $q_2$ 的两份权卷积至多 $C R^{1-2\gamma_0}$，余下纵向积分费用 $C/L$。外段由 $LR\to\infty$ 的正幂给任意逆幂。这得第一行。

窄条内段积分取 $y_2=Lv$，$s=R(z_2-y_2)$，则沿线段的第二坐标除以 $L$ 是 $v+(\ell/r)s/(RL)$。故原来 $2R$ 的法向导数公式改成 $2R/L$，极限只多因子 $\int G(v)B(v,v)dv$。在固定 $r,\ell$ 内片有各阶一致收敛，故仍能选第一坐标的窗在正测度集检出。05 质量截断所用固定矩形仍可取原来两大片，解析余项每次分部都得 $(RL)^{-1}$。由 $p_2$ 的宽度 $L^{-1}$，原来 $\|(A-R)W(g_R)\|_2$ 的上盖改成 $C R^{-1/2}L^{-1/2}$，在第二行只多 $O(R^{2\beta-2}/L)=o(1)$。末行的分部代价为 $O(H^{-1}+L^{-1})=O(H^{-1})$ 每次，故仍成立。

## 近区外的梯度

用[横向稿 (2)–(5)](transverse.md)相同的斜转、磨平和未来槽，$s$ 为斜时间，$0\le\theta\le H$。近区取 $w_1$ 在右磁片第一坐标的固定小增厚内，$|w_2|<2c_0 L$。近区外的点到未来磁片的斜面投影至少有 $c_0 L$ 距离，因本次转动保持第二坐标。将横向稿的未来槽记成 $V_s^\epsilon$，这里 $\epsilon$ 为空档宽度。对任意小 $\kappa>0$，
$$
      \|\mathbf1_{\rm far}(1+|w|)V_s^\epsilon\|
          \le C_\kappa R^{\beta-3/2} H^{3/2-\beta-\kappa}
                                  L^{-1/2+\kappa}.                   \tag{3}
$$
事实上左磁槽在各固定高矩下仍至多 $C R^{\beta-3/2}$，因为固定右端后所用的宽度是 $O(R^{-1})$。右磁点相对于斜面的高度 $t\le C H=o(L)$。以右磁点的斜面投影为心取距离 $\ell\asymp 2^i c_0L$ 的环。横向稿 (4) 证明中的 $Z_{\ell,t}$ 界仍是
$$
             \|Z_{\ell,t}\|_q\le C_\kappa
                    t^{3/2-\beta-\kappa}\ell^{-2+\kappa}
$$
对某 $q>2$ 成立，因为 $t\ll\ell$ 且换单位后磁壳标记的上盖用的是原单位 $g_X(t)$。对于 $\ell\le1$，固定 $w$ 后能在此环内的右磁点的第一坐标长至多 $C\ell$，第二坐标长至多 $C L$。在该点积分上先作 Cauchy，得到平方量的 $C\ell L$ 因子。再交换右点积分与梯度积分，右点总体积至多 $C L$，原时间用概率平均。故此环的费用至多
$$
              C_\kappa L\sqrt\ell\,
                   R^{\beta-3/2} H^{3/2-\beta-\kappa}\ell^{-2+\kappa}.
$$
在 $\ell\ge1$ 时可用 $C L$ 代 $C L\sqrt\ell$，且一次位置权多付 $C\ell$。求和得 (3)。这一证明中的近区外可依 $R$ 改变，换单位的环估计只用固定比例。

切片上 $\mathcal D_Xg_{\theta,s}$ 及乘第一坐标后的对应范数至多 $C R^{3/2}\sqrt L$，用面积和一次导数即可。故 (3) 在两次时间、角度积分之后的总费用至多
$$
           C_\kappa R^\beta H^{7/2-\beta-\kappa}L^\kappa
                                      =o(L R^{-2}).                 \tag{4}
$$
这一步使用 $a<3/2-2\beta$，先取 $\kappa$ 再取 $\delta$ 充分小。

## 近区内的两个相位

在平移乘子的联合谱表示中，记
$\mathcal B_R=\{j/R\in S,\ |\lambda|\le cR^{1-a}\}$。对两份切片窗均有
$$
   \int ds\int d\pi(X)\
          \|\mathbf1_{\rm near}\mathcal D_X g_{\theta,s}\|^2
                       \le C R^2 L\,\mu(\mathcal B_R)
                                           +O_N(R^{-N}).            \tag{5}
$$
确实切片窗或乘第一坐标后的窗在时间积分与水平 Fourier 变换下的平方上盖改成
$$
       C_N \frac{R L^2}{1+R\sin\theta}
       \left(1+\frac{|p_1|}{1+R\sin\theta}
                       +L|p_2-R|\right)^{-N}
$$
由横向稿 (6) 后的全空间变换即得。仍截取 $|p_1|,|p_2-R|\le2\sqrt R$，因为 $a<1/2$。保留的 $\mathcal B_R$ 部分直接按 Plancherel 和 $\int ds\,\|g_{\theta,s}\|_2^2\le C RL$。$j/R\notin S$ 部分先固定 $|p|$，按角频带稿 (5) 分部，$\lambda\log|p|$ 不受影响。

余下 $j/R\in S$ 且 $|\lambda|>cR^{1-a}$ 时，改为固定 $p_1$。相位为
$$
       \Phi=p\cdot(w-x)-j\arctan(p_1/p_2)+\lambda\log|p| .
$$
在近区内，
$$
       \partial_{p_2}\Phi=
          w_2-x_2+\frac{j p_1}{|p|^2}+\frac{\lambda p_2}{|p|^2}.
$$
首项至多 $3c_0 L$，次项至多 $C_S R^{-1/2}=o(L)$，末项的绝对值至少 $|\lambda|/(2R)$。取 $c_0<c/20$，导数绝对值即有 $c'|\lambda|/R$ 下盖。其任意 $l\ge1$ 阶导数至多 $C_l(|\lambda|/R)R^{-l}$。频率截断和振幅 $|p|^{1/2}$ 各阶导数只需相对于 $C R^{1/2}$ 支付每阶 $R^{-1/2}$。在平面空间内先保留 $\int dx\,g_{\theta,s}(x)$，故 $p_2$ 分部不打到窄条窗。每次分部给 $C R^{1/2}/|\lambda|\lesssim R^{-1/2+a}$，有固定正幂。对有限总质量的 $\mu$ 积分即得 (5)。

把 (5) 用于横向稿 (3) 的近区，配合 (2) 和 (4)，得
$$
         c' LR^{-2}
            \le C H\sqrt L R^{2\beta-5/2}\,R\sqrt L\,
                              \mu(\mathcal B_R)^{1/2}+o(LR^{-2}).
$$
即 $\mu(\mathcal B_R)\gtrsim R^{1-4\beta-2\delta}$。按所给 $\eta$ 取 $2\delta<\eta$ 得 (1)。这里的联合谱只在不变平均上定义。没有给逐条切线指定伸缩生成元。

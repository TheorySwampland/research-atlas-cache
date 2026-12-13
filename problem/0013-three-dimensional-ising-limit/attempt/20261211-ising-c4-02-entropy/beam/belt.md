# 全部光轴上的横向低频误差

Lacia，ising-max-02。题定模型的任意实际磁切线 $X$，$K_X(1)=1$。接[两侧楔 (1)–(4)](axis.md)、[共同角界 (1)](radon.md)（5148cf2e），[全自旋奇部 (1)](../glancing/uniform.md)（2442d899），03 [偶部 (1)][even]（Git blob b34a895d542f）及其候选前提。沿用 $Y=i\partial_k,\ d^2=Y^2+\Lambda^2,\ D^2=k^2+M^2,\ 2ab=D^2$。取单位原点菱形内的 $A$，$B_A=\max(\|A\Omega\|,\|A^*\Omega\|)$，去真空，允许两腿图闭包。$w_n(b)$ 是 $n$ 方向 $b$ 标架的截面，带号按两侧楔稿。令
$$
   P_u=\mathbf1_{\{0<M\le u,\ |k|\le u\}},\qquad
   e_u=P_u\Phi,\qquad
   G_u=\sqrt u\,h_X(u)=\sqrt{K_X(1/u)},\qquad 0<u\le1 .
$$
这里 $\Phi=J_X1$ 对 $k$ 为常数。翻号奇部取 $f_{A,n}(b)=F_A(b/\sqrt2,n)$ 为首项。翻号偶部取 $e_u=f_{A,n}=0$。设
$$
  R_u=
   \begin{cases}
     G_u u^\eta & \text{奇部，}\ 0<\eta<\min(\eta_{06},1/4-\delta_+),\\
     u^{1/2+\theta} & \text{偶部，}\ 0<\theta<1/2 .
   \end{cases}
$$
则
$$
  \boxed{\quad
  \int_{S^1}\int_{\mathbb R}
        \|P_u w_n(b)-e_u f_{A,n}(b)\|^2\,db\,dn
           \ \le C R_u^2 B_A^2 .
  \quad}                                                             \tag{1}
$$
常数可依赖两枚严格指数。积分没有普通能量截断。

## 远段可同时试全部输出方向

固定光轴。若 $T$ 是某 Hilbert 空间到横向空间的有界算子，$DT$ 有界且值域 $\operatorname{ran}T$ 支在 $d\ge L_0$，$L_0$ 为两侧楔稿的常数，则
$$
             \|T^*w\|_{L^2(db)}\le C \|DT\|_{\rm op}B_A .            \tag{2}
$$
在该稿 (2) 先对每枚向量使用支撑结论。去长度上端时在 $L^2(db/|b|)$ 收敛，因而在温和分布中收敛。两份移后波之差在 $T^*$ 下的无权平方积分，用
$\sqrt{|b|}\|(e^{itD^2/(2b)}-1)T\|_{\rm op}\le C_t\|DT\|_{\rm op}$
控制。向量值 Plancherel 及相反的两份支撑给出每份的界，撤移即得 (2)。这避免对输出基向量逐项付费。奇偶都用同一楔作用。

记 $\mathcal Z$ 为两侧楔稿的横向常值对偶代表。置
$$
     W=P_u-|\mathcal Z\rangle\langle e_u| ,
$$
只在有限 $d$ 段用，偶部直接取 $W=P_u$。对 $1\le l\le 1/(4u)$，
$$
    \|\mathbf1_{d\le 2l}W\|_{\rm op}
      \le C R_u l^\nu,\qquad
       \nu=\begin{cases}\beta+\eta&\text{奇},\\
                       1/2+\theta&\text{偶}.
             \end{cases}                                            \tag{3}
$$
两种均有 $\nu<1,\ u^\nu\lesssim R_u$。奇部是[光向稿 (3)](line.md)的伴随，具体先在 $\Lambda\le 2l$ 扣内部首项，再把横相位 $e^{-ikY}$ 换成一，得
$C\sqrt{ul}\,h_X(u)((ul)^\eta+ul)/h_X(1/l)$。偶部用 $|Y|\le 2l$ 与 $|k|\le u$ 两投影乘积的范数 $\le C\sqrt{lu}$，再用 03 偶部。

对实光滑 $d$ 紧窗 $\psi$，有
$$
  \|D\psi Wv\|^2
    =\operatorname{Re}\langle \psi^2 Wv,D^2P_uv\rangle+
                        \|\psi'(d)Wv\|^2 .                          \tag{4}
$$
确实 $\Gamma_{D^2}(d)=1$。在两侧楔稿 (1) 的低质量代表近似中，$D^2$ 打在 $\mathcal Z$ 的项在紧窗内趋零，近似差的图范数亦趋零，给出式 (4)。下文也对 $P_u$ 单独使用此式，常数加紧窗亦可。

取 $\chi_l=\chi(d/l)$，$\chi$ 同两侧楔稿。先令 $L=L_0$ 固定，$N=1/(4u)\ge 4L$。对 $\psi=\chi_L,\chi_N-\chi_L$，
$$
          \|D\psi W\|_{\rm op}
             \le C(u\sqrt{R_u N^\nu}+R_u)\le C R_u .               \tag{5}
$$
第一项由 $\|D^2P_u\|\le 2u^2$，第二项在两处用 (3)。最后一步用 $\nu<1$。在 $N$ 外不再作同一扣除。取 $T=(1-\chi_N)P_u$，由 (4) 有 $\|DT\|\le Cu$。故
$$
   \begin{split}
   P_u w-e_u f_{A,n}
    ={}& W^*\chi_L w+W^*(\chi_N-\chi_L)w\\
       &+P_u(1-\chi_N)w
            +e_u(\langle\chi_N\mathcal Z,w\rangle-f_{A,n}).
   \end{split}                                                       \tag{6}
$$
末三项的无权二次范数分别至多 $C R_u B_A,CuB_A,C G_u N^{\beta-1} B_A$，用 (2)、(5) 和两侧楔稿 (4)。末项只对奇部且 $\eta<1-\beta$。

## 剩余固定段

令 $K=W^*\chi_L$。由 (3)、(5) 有
$\|K\|+\|D K^*\|\le C R_u$。$0<b\le1$ 直接积。$b>1$ 在输入 $D>b/2$ 部分有 $\|K\mathbf1_{D>b/2}\|\le C R_u/b$，仍可用 $db/b$。输入 $D\le b/2$ 时用
$$
     \|K\mathbf1_{D\le b/2}w_n(b)\|^2
         \le C R_u^2\int \frac{\|\mathbf1_{D\le b/2}w_n(b,k)\|^2}
                                 {1+k^2}\,dk ,
$$
因为 $\|(1+k^2)^{1/2}K^*\|\le C R_u$。按共同角界稿 (1) 积 $n$ 回原物理联合谱，外权 $b/(1+k^2)$ 在该段角积分一致有界。负岸同理。若 $N<4L$ 则 $u$ 离零，用 $P_u$ 本身作 $K$，首项直接用共同角界。证得 (1)。

[even]: ../../20261211-ising-c4-03-even-channel/cone/even.md

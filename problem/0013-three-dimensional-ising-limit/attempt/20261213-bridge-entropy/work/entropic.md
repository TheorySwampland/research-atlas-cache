# 一枚应力响应的对数与投影相对熵

## 结论

在两种双迹分支上都适用。沿用[两方向稿](stop.md)的实际切线、内部型、应力首项、端点平衡及各自候选前提，另用[长平台稿第 2、4 节](index.md)。记 $X[L]=\sigma_{\log L}X$，$H=M^2$，$r=\Lambda$，$U=J_c1$，按 [03 余弦判据 (1)–(4)][neu] 取
$$
  C_p=J_c\frac p{H+p^2},\qquad
  A_p=\langle U,C_p\rangle^{-1},\qquad
  w_p=e^{-pr}\zeta-A_p C_p,\qquad
  \Delta_p=p^{-1}\|(H+p^2)^{1/2}w_p\|^2 .
$$
$A_p, A_p+\Delta_p$ 一致上下有界且严格正，$A_p(X)=A_1(X[1/p])$，$\Delta_p$ 同样换单位。下文所有配对取实部。对 $0<p<1/2$ 用 $T=-\log p$，$q=2-p$，定义
$$
 \begin{aligned}
     D(X)&=\log\frac{A_1+\Delta_1}{A_1},\\
     F_X(q,p)&=\langle e^{-qr}\zeta,C_p\rangle,\\
     I_p(X)&=1+\frac{q^2-p^2}{q}\left(F_X(q,p)-\frac12\right).
 \end{aligned}
$$
$I_p$ 是常数一与 $2F$ 的凸组合。$F$ 只测一份预解波的真长度响应。由于 $\langle\zeta,C_p\rangle=1/p$，也可把 $pF$ 读作总质量一的**有符号**测度 $p\langle \zeta,E_r(dr)C_p\rangle$ 的 Laplace 变换，$E_r$ 是真长度谱测度。参考值 $1/2=1/(p+q)$ 来自密度 $p e^{-pr}$。这里没有把该有符号测度认作概率。

存在统一 $\eta>0$，对一切充分小的 $p$，所有实际切线上 $I_p\asymp1$，且有
$$
 \boxed{\quad
 \left|\log I_p(X) -\log A_1(X)+\log A_1(\sigma_T X)- D(X)\right|
        \le C p^\eta\big(D(X)+D(\sigma_T X)\big).
 \quad}                                                            \tag{1}
$$
误差中没有独立的常数项，所以能处理无限质量回归及稀疏游走。

$D$ 确是一份二元测量的相对熵。在内积 $\langle\cdot,(H+1)\cdot\rangle$ 的图空间中，将 $A_1 C_1$ 及 $e^{-r}\zeta$ 归一化，测量到第一条直线的正交投影。两分布是 $(1,0)$ 与 $(s,1-s)$，其中 $s=A_1/(A_1+\Delta_1)$，因为 $\langle U,w_1\rangle=0$。前者相对后者的 KL 散度就是 $D$。这是投影熵，未使用区域代数的纠缠熵。

**有耗散的尺度恒等式。** 取 $\epsilon=Cp^\eta<1/4$，$L_\pm=\log A_1\pm\epsilon D$。则
$$
 \boxed{\quad
 (1-2\epsilon)D+L_+-L_+\circ\sigma_T
   \ \le\ \log I_p
   \ \le\ (1+2\epsilon)D+L_- -L_-\circ\sigma_T .
 \quad}                                                            \tag{2}
$$
若每步响应不超过参考值，$L_+$ 就是有界递增量，增量至少 $(1-2\epsilon)D$。未证该单边界。无条件地，任一反例的端点平衡测度 $m$ 对每个充分小的固定 $p$ 均须满足
$$
          m\{X:F_X(2-p,p)>1/2\}>0.                                 \tag{3}
$$
甚至允许右侧参考值增大到使 $\log I_p=\tfrac14D$ 的阈值。对不变概率 $\pi$，有 $\int\log I_p\,d\pi\ge c\int b\,d\pi$，$b$ 为单位距应力迹二点。在零双迹情形还必须有相反符号的迟到波，见第 4 节。

## 1　消除反向预解式

单凭短长度首项可得 $F_X(2-p,p)=(A_1+\Delta_1)/(2A_p)+O(p^\eta)$。这样的加性误差在 $D$ 很小时可能大于主项。以下用一次共轭把误差变成两个不同尺度缺陷的乘积。

写 $B_s=(H+s^2)e^{-sr}\zeta$，按图空间对偶读。由[余弦判据 (2) 证明][neu]中同一指数交换公式，对 $q=2-p$ 有
$$
                   B_q=q e^{-(q-1)r} B_1.                           \tag{4}
$$
具体可先将 $\zeta$ 换成 $z_b=A_b C_b$。右端再加 $(1-q)e^{-qr}H z_b$ 即为左端。该式对实 $q$ 用长度乘子的二重交换子或令 $f=e^{-r}$，对 $f^q$ 作多项式近似。后一种做法可先用 $(f+\delta)^q$，减去常数 $\delta^q$，对固定 $\delta$ 在 $[0,1]$ 以二阶范数近似。去 $\delta$ 时交换子中的二阶项带 $f^2$，一阶系数在质量图乘子范数中收敛，因为 $q>1$。再送 $b\downarrow0$，用 $\|Mz_b\|\lesssim\sqrt b$ 和同稿 (3)–(4) 的图收敛。

以 $z_p=A_p C_p$ 配 (4)。左端是
$$
             p A_p+(q^2-p^2) A_p F_X(q,p).
$$
右端除以 $q$ 后为
$$
 \begin{aligned}
 \langle B_1,e^{-(q-1)r}z_p\rangle
 &=\langle B_1,e^{-r}\zeta\rangle-
            \langle B_1,e^{-(1-p)r}w_p\rangle\\
 &= A_1+\Delta_1-K_p,\qquad
 K_p=\langle (H+1)w_1,e^{-(1-p)r}w_p\rangle .
 \end{aligned}
$$
末行用 $B_1=(H+1)w_1+A_1 U$ 及 $\langle U,w_p\rangle=0$。故恰有
$$
                 \boxed{\quad A_p I_p=A_1+\Delta_1-K_p .\quad}       \tag{5}
$$
没有第二份交换 $p,q$ 的响应。

## 2　交叉项的小因子

由[长平台稿 (4)](index.md)，在 $X[1/p]$ 的单位下对 $w_1$ 使用零点消去，拉回即为
$$
   \|\mathbf1_{r\le l}w_p\|
      \le C\sqrt l\,(pl)^\eta\sqrt{\Delta_p}\qquad(pl\le1).
$$
$pl\ge1$ 同式直接用 $\|w_p\|\le p^{-1/2}\sqrt{\Delta_p}$。故
$$
    \|e^{-(1-p)r}w_p\|\le C p^\eta\sqrt{\Delta_p}.
$$
质量范数也有此界。事实上按[长平台稿第 2 节](index.md)的正弦分拆，乘子 $f=e^{-(1-p)r}$ 可写作 $2\sin g$，补入 $2\cos g$ 给出
$$
    \|M(fw_p)\|^2\le 4\|M w_p\|^2+4\|g'w_p\|^2
                   \le C (p+p^{2\eta})\Delta_p .
$$
取 $0<\eta<1/2$，由图 Cauchy 得
$$
                |K_p|\le C p^\eta\sqrt{\Delta_1\Delta_p}.
$$
在 (5) 取对数，因 $D\asymp\Delta_1$ 得 (1)。

## 3　任意长步与三段检验

(2) 由 (1) 移项即得。若 (3) 失败，或更一般地 $\log I_p\le D/4$ 于 $m$ 几乎处处，则
$$
         L_+\circ\sigma_T-L_+\ge D/4.
$$
$L_+$ 有界 Borel，在固定集各点连续。对 $A_1$ 用质量端截断，对 $2\|e^{-r}\zeta\|^2$ 用[两方向稿第 1 节](stop.md)的紧窗逼近及一致两端尾。按该稿第 2 节的端点平衡，对任意实 $T$ 可用 $\int_0^T L_+(\sigma_t X)dt$ 将差化成一步差。故 $D=0$ 于 $m$ 几乎处处，违反同稿第 3 节所引正长度严格正性及 [03 余弦判据 (2)][neu]。对不变概率，直接积分 (2)，再按[长平台稿第 4 节](index.md)的包络分割得所述界。

甚至在任一轨道、任一有限区间 $J$ 上，
$$
   \int_J \log I_p(\sigma_t X)dt
      \ge c\int_J b(\sigma_t X)dt-C(1+T).
                                                                    \tag{6}
$$
因为 (2) 的差分只付两端各 $T$，且长平台稿的包络估计给 $\int_J b\le C\int_J D+C$。在 (6) 中固定 $p$ 后，持续有迹的轨道必须有正的平均对数响应。

还有一条无端点量的局部恢复式。固定中间切线 $Y$，则
$$
          D(Y)=\lim_{p,u\downarrow0}
          \log\frac{I_p(Y[p])\,I_u(Y)}{I_{pu}(Y[p])}.                \tag{7}
$$
两端独立趋零，误差一致为 $O(p^\eta+u^\eta)$，直接相减 (1) 三次。因而不能直接假定一份长响应至少为两段响应乘积。只要中点有正的投影熵，在两端都足够远时就严格反向。

## 4　零双迹时有正反两种迟到波

取[零双迹稿 (Z+)](return.md)的不变概率 $\pi$。在此节令
$$
 S_R=J_c[\sin(RM)/M],\quad P_l=\mathbf1_{r\le l},\qquad
 d_X(s)=\langle P_1\zeta,S_{e^s}\rangle-1,\quad s\ge0 .
$$
$S_R$ 支在 $r\le R$，范数 $\lesssim\sqrt R$，按 $R$ 以 $1/2$ 次幂连续。均由余弦有限传播和质量累计上盖给出。由 [02 对偶二次矩 (2)][dual] 得
$$
      \langle\zeta,S_R\rangle=R,\qquad
      \langle r^2\zeta,S_R\rangle=R^3/3.
$$
可先将时间区间 $[-R,R]$ 的半权指示卷上偶的光滑近似恒等，普通范数极限用 $\min(R,1/M)$ 作控制，支撑在同一个有界长度段。第一式不需要零双迹。利用
$\langle P_l\zeta,S_R\rangle=l(1+d_{X[l]}(\log(R/l)))$ 于 $l\le R$，在第二式中写 $r^2=R^2-\int_0^R 2l\mathbf1_{r\le l}dl$ 于波支撑内，得
$$
              \int_0^\infty 3e^{-3s}d_{X[e^{-s}]}(s)ds=0            \tag{8}
$$
（取 $R=1$）。故 $\bar d(s)=\int d_X(s)d\pi$ 连续，按同一正权积分为零。

还要排除 $\bar d\equiv0$。为此将
$C_p=\int_0^\infty p e^{-pR}S_R\,dR$，
$e^{-qr}=\int_0^\infty q e^{-ql}P_l\,dl$
代入 $F$。$R\le l$ 时配对正好为 $R$，在全象限减去 $\min(R,l)$ 的积分即减去 $1/(p+q)$。余部换 $R=l e^s$，用不变性得
$$
     \int F_X(q,p)d\pi-\frac1{p+q}
        =\int_0^\infty\frac{2pq e^s}{(q+p e^s)^3}\bar d(s)ds .      \tag{9}
$$
积分均由 $|\langle P_l\zeta,S_R\rangle|\le C\sqrt{lR}$ 控制。取 $q=2-p$ 和一枚充分小的固定 $p$。由 (2) 与 Jensen，左端至少 $c\int b\,d\pi\ge c b_*$。结合 (8) 得
$$
         \boxed{\qquad \min_{s\in[0,S]}\bar d(s)<-c_*<0<c_*<
                             \max_{s\in[0,S]}\bar d(s).\qquad}        \tag{10}
$$
这里 $S<\infty,c_*>0$ 仅依统一常数和 $b_*$。先按 $|\bar d|\le C(1+e^{s/2})$ 将 (9) 的尾截到小于下界一半，所得紧段内 $\bar d_+$ 对 $3e^{-3s}$ 的积分有统一正下界。再由 (8) 及同一尾界截取负部。

(10) 涉及实波的平均迟到响应。特别在这一分支，猜测所有晚到部分与短段常波的配对非负也足以导出矛盾。波的上支撑、质量正性和预解式的正性各自都没有给出这类交叉配对的符号。对一般双迹，第 1–3 节仍给出放大的必要性，但第 4 节的第二矩等号没有沿用。当前尚不能把 (2) 中的 $\log I_p$ 控制在耗散以内，未证 C。

[neu]: ../../20261211-ising-c4-03-even-channel/ray/neumann.md
[dual]: ../../20261211-ising-c4-02-entropy/beam/dual.md

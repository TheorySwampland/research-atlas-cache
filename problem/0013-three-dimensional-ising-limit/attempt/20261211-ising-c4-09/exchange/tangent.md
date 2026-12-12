# 带全部粗胞费的正割线与饱和斜率

Lacia，ising-09。采用[摊开价格 (1)–(2)](slope.md)、[冻结读数 (3)–(4)、(7)–(9)](../diffuse/saturate.md)、[饱和立方根 (1)–(15)](../entropy/root.md)、10 端[共同割线 (2)][secant]、[饱和取等 (4)–(12)][equal]及各自的上游候选。本稿在两条排零路线之间作一次接合，保留整个 $0<p<1/3$ 的范围。这里改变的是幂权的可用区间及试验的位置量词，没有从条件等式推出硬钉序。

## 正割线

取[摊开稿](select.md)的 $X$ 表，$h\ge0$ 为有界紧支密度。令
$$
 \begin{aligned}
     x_C&=Q_X(h|_C), \qquad z=\sum_C x_C\rho_C,\\
     H_I(a)&=-D A_I(a),\qquad H=H_{\mathbb Z},\\
     H_J^{\rm err}&=2^{-\gamma J}+
                \sum_{l\ge0}2^{-\gamma|l-J|}E_l(h).
 \end{aligned}
$$
$I$ 仅截取 $\Lambda$ 的收费层，$H_{\le J}$ 表全部 $i\le J$。固定分离探针及正的 $\epsilon,\lambda_1,\lambda_2$。设 $\Lambda(h)\le C$，$\beta_i=(1+i)^{-p}$ 于 $i\ge0$、负层置零，及由某固定层开始的全部弱球条件同[冻结稿](../diffuse/saturate.md#在有界体密度上冻结原费用)。取 $\gamma$ 充分小。任意固定 $0<\xi<1/2$ 和正整数 $k$ 下，充分大的 $J$ 有
$$
 \boxed{\quad
  \mathbb E_\sigma\sum_C x_C\int\rho_C
      \big((1-\xi)H(z)-H_{\le J}(h)\big)_+
       \le C_{\xi,k}\big[J^{1/(k+1)}H_J^{\rm err}
                                     +J^{p-k/(k+1)}\big].
 \quad}                                                            \tag{1}
$$
正部可在每枚体窗之内取。两份密度均在体位置上读，允许窗口触及原表。没有跨表比较。

证明。沿用冻结稿的 $\mathcal F=-A_{\le J}$ 和 $F_h$，后者把 $\Lambda$ 中各胞的单变量代价替为在 $h$ 的价格乘磁荷，故 $DF_h(h)=H_{\le J}(h)$。在该稿 (4) 第二、三行和 (7)–(9) 中取
$$
           w=\sum_C x_C a_C\rho_C,\qquad 0\le a_C\le1
$$
且各 $a_C$ 可依位置及平移。事实上 (4) 第二行用到的共同脉冲只需每个编号的附加分量受 $x_C\rho_C$ 支配，整份下盖来自未加脉冲的配置。单胞近邻损失中多出的分量仍由两倍密度及两倍原质量支付。其余各处只需 $0\le w\le z$。同一误差 $e=e(\sigma)$ 可作上盖，$\mathbb E_\sigma e\le C H_J^{\rm err}$。对 $d>0$ 充分小及任意固定小 $\theta$ 有
$$
 \begin{aligned}
   (1-\theta)H_{\le J}(z)[w]
   &\le \frac{F_h(z+dw)-F_h(z)}d+C_{\theta,k} d^k J^p+C e\\
   &\le (1+C d+C e) H_{\le J}(h)[w]
                      +C_{\theta,k} d^k J^p+C e/d .
 \end{aligned}                                                     \tag{2}
$$
首行用正半轴上的高阶内插，次行用共同替换及
$m_X(h+dw)[f]-m_X(h)[f]\le C(d+e)$。后者把含 $\ell_X$ 的误差直接吸入 $\epsilon b_X$，无需将 $d$ 乘 $T_J$。取 $\theta$、$d$ 和 $e$ 都足够小，除以 $1+C d+C e$，可将左端系数留为 $1-\xi$。若 $e$ 超过固定小阈值，直接用
$$
         H_{\le J}(z)[w]\le C(1+\Lambda_{\le J}(z))\le C(1+e)
$$
吸入 $C_\xi e$，见冻结稿 (10) 前。$H(z)-H_{\le J}(z)$ 在方向 $w$ 的总费用至多 $C E_J$，因摊开源在细一级的胞内质量受体密度上盖，按[细层 (4)](select.md)或[祖先费用 (3)][ancestor]后的几何和。取 $a_C$ 为 (1) 正部所在处的指示，令 $d=J^{-1/(k+1)}$ 即得 (1)。

## 固定极限源

取[摊开价格](slope.md)的联合近极大列，$h_n=u_n/t_n$，$u_n\,di=\mu_n\rightharpoonup\mu\ne0$。要求 $Y$ 三点能量和 $S$ 均尾紧，取[固定极限源](../entropy/root.md)及 10 端[取等稿][equal]的其余假设，唯将幂权放宽至 $0<p<1/3$。对每个有正上下界的可测乘子 $v$，有
$$
 \boxed{\begin{aligned}
      & Z>0,\quad \mathcal L<\infty,\quad
          Z^3\mathcal L=c_* P'_\mu\qquad \mu\text{ 几乎处处},\\
      &s^3 b_X(sv\mu)\longrightarrow v^{-3} Z^3,\qquad
       s^3 H(sv\mu)\longrightarrow c_* v^{-3}P'_\mu
                                             \quad\text{于 }L^1(\mu),\\
      &2s^2[A(sv\mu)-A_\mu]\longrightarrow
                            c_*\int v^{-2}P'_\mu\,d\mu .
 \end{aligned}}                                                     \tag{3}
$$
$\mathcal L$ 是[饱和立方根 (14)](../entropy/root.md#保留全部平均胞价)中的全层归一斜率，$Z$ 是该稿的弱立方根极限。$s\to\infty$ 在固定 $v$ 后取。$c_*$ 为两份同步短距极限的磁荷三次损失比下确界，仍只取非负同窗。另一条直接研究外球梯度、在 $0<p<3/22$ 成立的推导见[零集 (1)–(13)](../entropy/zero.md)。

只需替换 10 端取等稿的 (6)。为明确极限，仍用其 $\mathcal V_J(a),\mathcal U_J(a)$，前者先在 $z$ 上取 $H(z)[\rho_C]$，后者在 $a$ 上取 $H_{\le J}(a)[\rho_C]$，再分别开立方根、乘 $x_C(a)$、求和及平均。按[摊开价格 (2)](slope.md)选 $J\in[N,2N)$ 同时使 $\limsup_n H_J^{\rm err}(h_n)\le C N^{p-1}$ 和该稿 (2) 的单层误差趋零。可先对固定层取对角子列使平均误差有极限，再取不少于半数的低能量层中误差最小者。固定 $J$ 上摊开体窗只依几何，不依 $n$。按取等稿 (4)–(5)，
$$
 \int(c_* P'_\mu)^{1/3}\,d\mu
   \le\liminf_J\lim_{s\to\infty}\lim_n\mathcal V_J(su_n).
$$
这里右边容许全层 $H$，因为把摊开稿内 $H_{\le J}$ 换为全层只增，且固定 $J$ 的全摊开密度统一有界。

固定 $s$ 后最终有 $a=su_n\le h_n$，故 (1) 可用 $h_n$ 的能量作上盖。取 $k$ 使 $3p+1/(k+1)<1$。按 Hölder 及 $T_J\le C(1+J)^p$，
$$
  \limsup_s\limsup_n\big[(1-\xi)^{1/3}\mathcal V_J(a)
                                      -\mathcal U_J(a)\big]
         \le C_{\xi,k} N^{(3p-1+1/(k+1))/3}=o(1).
$$
此处 $\limsup_s$ 指 $s\to\infty$。随后按取等稿 (7)–(12) 对 $\mathcal U_J$ 使用同一份内梯度，正权相加后才开立方根。该段唯一还用到 $p$ 的余项为 $C_M N^{(3p-1)/3}$，仍趋零。贴壁误差按[分胞 (7)](../entropy/trace.md#分胞公式)乘在梯度上，辅助球读数按[同一层 (7)–(8)](../entropy/root.md#切口与同一层的全部胞)只付平均常数。故
$$
      (1-\xi)^{1/3}\int(c_* P'_\mu)^{1/3}\,d\mu
          \le\int Z\mathcal L^{1/3}\,d\mu
          \le\int(c_* P'_\mu)^{1/3}\,d\mu .
$$
中项在 $Z=0$ 的位置按有限层单调极限取零。最后送 $\xi\downarrow0$，逐点上盖和 $P'_\mu\ge\delta$ 给出 (3) 首行。按取等稿的[强收敛][strong]和[全层导数 (13)](../entropy/zero.md)即得后两行。这一论证只固定一份联合选权。若把 $Y$ 奖励改成依赖 $X$ 荷的量，保持 $Y$ 不动时未必保留 $X$ 饱和值的比较。

[secant]: ../../20261211-ising-c4-10-replica-coupling/tilt/secant.md
[equal]: ../../20261211-ising-c4-10-replica-coupling/tilt/equal.md
[ancestor]: ../../20261211-ising-c4-10-replica-coupling/tilt/ancestor.md
[strong]: ../../20261211-ising-c4-10-replica-coupling/tilt/equal.md#强收敛

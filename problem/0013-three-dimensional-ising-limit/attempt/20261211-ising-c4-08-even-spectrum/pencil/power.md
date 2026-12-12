# 从单格的可和估计到固定幂

本端 Lacia，条件命题。使用[热核宽度稿](window.md)、[格均值与热耗散稿](density.md)及它们的候选上游。这里明确列出额外的单格输入 (H)。单独依靠[低法向能量稿](../crest/shore.md)不够。下面不假设 $\alpha$ 逼近端点时常数有界。

## 所需单格输入

按[热核宽度稿 (3)](window.md#改在正频率分割)，用 $P\ge2$、$\delta=P^{-3}$、$E=\mathbf1_{\{P^3\le a\le2P^3\}}$、$L=P l$、$\sigma=\sqrt{\delta L}$、$R_x=A'-A$。可以替换所用真空窗，只要 (3) 的两式及缩放分格公式仍成立。单位坐标的 $v$ 为单格真空波，单位横窗 $H$ 支在 $[-2,2]$，$\|H\|_1\le1$。若另有 $\|H'\|_1\le1$，还要求下述上盖适用于 $Nv$。$U_c$ 表搬回原单位并移中心到 $c$。取
$$
    d_x(c;T,\sigma)=
       \mathbb E_x\min(1,T\Lambda([c-\sigma,c+\sigma])) .
$$
要求存在 $p_0>1/12$、$\delta_0,\eta>0$，以及固定 $C_1$，使在 $P^{-\delta_0}\le l\le P^{\delta_0}$ 和所用中心上，
$$
 \boxed{\quad
 \|E R_x U_c v\|\le C_x P^{-\eta}
      +C_{x,D}\sum_{R,j} R^{-D}Q_j^{-p_0}
       \sqrt{d_x(c;C R^{C_1}L,C R^{C_1}\sqrt{Q_j}\,\sigma)} .
          \quad}                                                     \tag{H}
$$
这里 $R=2^k,\ k\ge0$，$Q_j\ge1$ 满足 $\sum_j Q_j^{-\epsilon}<\infty$ 对每个 $\epsilon>0$，$D$ 可取充分大的固定数。允许 $Q_j$ 另依赖 $R$ 而上述和有共同上盖，或只多 $R$ 的固定幂。只用到 $\|ER_xU_cNv\|$，故无需撤去 $E$。在[原横格稿 (5)](../../20261211-ising-c4-03-even-channel/seam/cell.md#单格估计和格数)的远中心和小 $l$ 的粗界可用时，只须在 $|c|\le2P^{2/3}$ 使用 (H)。具体要求小 $l$ 端的 $dl/l$ 积分在 $l<P^{-\delta_1}$ 有固定幂小量，对充分小的任意固定 $\delta_1>0$ 即可。使用[热宽稿 (5)](window.md#单格的谱截断)及粗 $d_x\lesssim T\sigma$ 已有此性质。

## 结论

在 (H) 下，对固定同侧测试 $x$，取
$$
              \max(1/3,1-4p_0)<\alpha<2/3 .
$$
则[热宽稿 (1)](window.md#壳估计)的格均值满足
$$
 \boxed{\qquad U(t)\le C_x e^{-\epsilon t}
                   \quad(t\ge0)\quad}                              \tag{1}
$$
对某个 $\epsilon>0$ 成立。若 (H) 对 $x,kx$ 都成立，对固定横窗宽度 $I$ 有某个 $\epsilon'>0$ 使
$$
  \sup_{\substack{c\in\mathbb R,\ f\in C_c^\infty(c+I)\\
                                      \|f''\|_2\le1}}
        \|\mathbf1_{\{A\le a\le2A\}}H_f x\|
             \le C_{x,I}A^{-5/6-\epsilon'}\qquad(A\ge2).            \tag{2}
$$
上述两式的中心允许按标签平移时要求 (H) 具备同一量词。常数依赖固定输入，未要求所有局域元有共同的 $\epsilon$。

## 有限时间包络

对 $T\ge0$ 引入
$$
              M_T=1+\sup_{0\le t\le T}e^{\epsilon t}U(t).
$$
它总是有限。下文估计先对所有充分小的 $\epsilon$ 一致，直到最后才选定。对 $s\in[0,T]$、$r=e^{-s}$、$u,h>0$，有
$$
  \int\omega(y-w)d_x(y;u,h)\,dy
       \le C_x M_T e^{-\epsilon s}
              \max(1,(h/r)^\epsilon)(uh)^{1-\alpha}.                \tag{3}
$$
若 $h\le1$，按[热宽稿 (7)](window.md#固定宽度窗内合格)取
$t=\min(s,\log(1/h))$ 即得。若 $h>1$，以 $\min(1,uh)$ 的常数倍作粗上盖，利用 $e^{-\epsilon s}(h/r)^\epsilon\ge1$ 即可。

设 $z_*=\sigma/r$，将 (H) 先按 $\omega(y-w)dy$ 取二次范数，中心 $c=y+c_0$，$c_0$ 任意。对每一项用 (3)，得到
$$
 \|E R_x U_{y+c_0}v\|_w
      \le C_x\left[
           P^{-\eta}+\sqrt{M_T e^{-\epsilon s}}\,
                 l^{3(1-\alpha)/4}\max(1,z_*^{\epsilon/2})\right].
                                                                    \tag{4}
$$
确实 $L\sigma=l^{3/2}$，$\sqrt{Q_j}$ 同时进入 $h$ 和 $uh$，所需级数为
$$
                 \sum_j Q_j^{-p_0+(1-\alpha+\epsilon)/4}.
$$
由 $\alpha$ 的选择，可预留严格负幂，使 (4) 常数在 $\epsilon\downarrow0$ 一致。$R$ 的各固定幂均可由 $D$ 支付。若 (H) 只适用于近中心，(4) 的左端相应加此限制，其余部分按原稿在整窗处理。

取 $S=\sqrt2P^{3/2}$。在 $|\log(Sr^{3/2})|\le c_* s$、$s\ge2$，有
$$
 \boxed{\quad
       \|\mathbf1_{\{S\le K\le2S\}} A_y x\|_w
        \le C_x r^{-(1+3\alpha)/2}S^{-1-\alpha}
                          \sqrt{M_T e^{-\epsilon s}} .
       \quad}                                                       \tag{5}
$$
这里 $A_y$ 和 $K$ 如热宽稿，$c_*>0$ 先取充分小，$\epsilon$ 再取充分小。具体在该稿 (8) 的中段 $P^{-\delta_1}\le l\le P^{\delta_1}$，先取 $0<\delta_1<\min(\delta_0,\eta,1/20)$。$\sigma\le r$ 用 $N/a$ 合格，交换子费用仍为 $P$ 的负幂，其中
$\|E R_x U_{c_i} Nv_i\|$ 可以保留 $E$，因为 $N,a$ 强对易。$\sigma>r$ 用一次范数。于是 (4) 第二项进入该稿 (9) 只多花
$\max(1,z_*^{\epsilon/2})$，无穷端可积条件为 $\epsilon<3\alpha-1$，零端条件不变。第一项积分至多 $C_x P^{-\eta+\delta_1/4}$。大 $l$ 用该稿 (3) 第二行，小 $l$ 用假设中的粗界，余项合计至多 $C_x P^{-\eta_1}$ 对某个固定 $\eta_1>0$ 成立。所需主项还含 $(Pr)^{(2-3\alpha)/2}$，故先取 $c_*$ 小到 $|\log(Pr)|\le c_*s+1$ 时 $P^{-\eta_1}(Pr)^{-(2-3\alpha)/2}\le C e^{-\eta_1 s/2}$，再取 $\epsilon<\eta_1$。低阶平移图、截尾和远中心处理如原稿。除以 $P^{5/2}r^{3/2}$ 得 (5)。

## 固定热长度

给定 $T\ge t$，在 $s\in[t-L,t]$ 作归一平均，$L\ge1$ 固定，先要求 $t\ge2L$。写
$$
                     W=M_T e^{-\epsilon(t-L)} .
$$
则 $U(s)\le W$，(5) 中的平方根也可用 $\sqrt W$。故[格质量稿 (4)–(5)](density.md#热耗散)给
$$
          X_s(\lambda)\le C\lambda^\alpha W,\qquad
          \overline Y(\lambda)\le C L^{-1}\lambda^{1+\alpha}W .
$$
设 $R_0=\sqrt L$、$S_*=R_0 r^{-3/2}\lambda^{-1/2}$。对 $|\log\lambda|\le b_0 t$，取 $b_0>0$ 充分小于 $c_*$，则对充分大的 $t$，按[格质量稿 (6)](density.md#随密度改变能量门槛)逐壳求和得到
$$
 \begin{aligned}
   \|\mathbf1_{\{K>S_*\}}K A_y x\|_w
        &\lesssim_x r^{-1/2}R_0^{-\alpha}
                                     \lambda^{\alpha/2}\sqrt W,\\
   \|\mathbf1_{\{K\le S_*\}}K^2 A_y x\|_w
        &\lesssim_x r^{-2}R_0^{1-\alpha}
                                      \lambda^{(\alpha-1)/2}\sqrt W .
 \end{aligned}                                                       \tag{6}
$$
明确地，近段由 (5) 两端几何求和，外端粗壳在除去 $r^{-1/2}$ 和 $r^{-2}$ 后分别至多 $C e^{-2c_*s/3}$ 与 $C(e^{-c_*s/3}+r^2)$。故可先取 $b_0<c_*/20$，再取 $\epsilon<b_0/10$，$\sqrt W\ge e^{-\epsilon t/2}$。只要求 $t\ge t_0(L)$，此后隐常数可独立于 $L$。

代入[格质量稿 (7)–(8)](density.md#随密度改变能量门槛)，低端出现 $R_0^{1-\alpha} L^{-1/2}=R_0^{-\alpha}$，高端出现 $R_0^{-\alpha}$，交叉误差为 $O(L^{-1/2})$ 倍。含 $r$ 的项由 $\lambda$ 的范围及 $W$ 的下盖支付。在 $|\log\lambda|>b_0t$ 用 $X_s\le C_x\min(1,\lambda)$，还可要求 $\epsilon<b_0\min(1-\alpha,\alpha)/2$。于是同稿的[粗细格比较](density.md#格上的递推)给
$$
                U(t)\le C_x L^{-\alpha/2}M_T e^{-\epsilon(t-L)}
                         \qquad (t\ge t_0(L),\ T\ge t).
$$
先取 $L$ 充分大，再取 $\epsilon>0$ 充分小，使 $C_x L^{-\alpha/2} e^{\epsilon L}\le1/2$。对 $t\le T$ 取上确界得 $M_T\le C_{x,L}+M_T/2$，故 (1) 成立。这里不能先要求 $e^{\epsilon s}U(s)$ 在全时间轴有界。

由 $x,kx$ 的 (1) 共同用一次横移 Sobolev，得[格质量稿 (10)](density.md#回到任意横窗)的 $C_x(uh)^{1-\alpha} h^\epsilon$ 版本，$\epsilon$ 允许减小。仍用原稿的固定阶谱尾，改取 $J=c\log P$，$c>0$ 充分小。中段 $R=2e^J$，$h\le C R P^{-1}e^{J/2}$、$uh\le C R^2e^{3J/2}$，故 $h^\epsilon$ 支付该段全部 $R$ 和 $l$ 幂后尚有 $P$ 的负幂。大、小两端与远中心保持固定幂，得 (2)。

## 位置概率

若 (H) 的参数及下游 $\epsilon$ 对稠密测试族共同有效，(1) 还给某个 $\delta>0$，使每枚指定切线内部位置谱几乎处处的标量概率 $\nu$ 满足
$$
 \begin{aligned}
      \nu([y-r,y+r])&\ge r^{1-\delta}&&(\nu\text{ 几乎每个 }y),\\
      \nu([y-r,y+r])&\le r^{1+\delta}&&(dy\text{ 几乎每个 }y)
 \end{aligned}
$$
对充分小半径成立。按[整数半径求和](density.md#从截断均值到两种取样)分别取阈值 $e^{\pm 2\delta s}$，$2\delta<\epsilon$ 即可。一般只知 $\epsilon$ 对各固定输入为正时，回传共同事件为
$$
     \limsup_{r\downarrow0}\frac{\log\nu([y-r,y+r])}{\log r}<1
                      \quad (\nu\text{ 几乎每个 }y),
   \qquad
     \liminf_{r\downarrow0}\frac{\log\nu([y-r,y+r])}{\log r}>1
                      \quad(dy\text{ 几乎每个 }y).
$$
可以对可数个正 $\delta$ 取并，不能据此声称不同谱点的维数缺口有共同正下盖。本页所有固定幂结论均保留 (H)。

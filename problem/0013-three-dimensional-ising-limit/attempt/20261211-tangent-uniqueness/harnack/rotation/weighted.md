# 趋零虚度比的质量与自旋联合纪录

Lacia，t16v。采用 07 [极点纪录 (5)–(6)][record]、[实紧段 (1)–(3)][sector]、02 [角阶零点 (1)][zero]、[单磁系数 (1)][mag]、08 [磁偶极 (1)][dipole]及所列候选输入。固定题定模型的实际归一磁切线。这里关心虚度比 $d$ 趋零的速度，单独记录低质量和低 $|MS|$ 同时成立的部分。仍须另证[角平均紧性](detection.md)。本页不使用磁系数全一假设。

## 要排除的纪录

记 $q\ge1$，$0<d\le1/2$，$\ell=\cos$ 或 $\sin$。$M,S$ 为全输出质量和静止自旋，$J=MS$，$m$ 为单磁输入质量，$\mathcal I$ 为磁等距，$\Phi=\mathcal I1$。置
$$
 \begin{gathered}
     V_{X,q}(d)=\mu(\ell(qx))\mathcal I
                           [(1+m^2/(d q^2))^{-1}],\qquad
     h_X(L)=g_X(1/L)/\sqrt L,\quad g_X(t)=\sqrt{K_X(t)},\\
     P_L=\mathbf1_{\{M\le L_0L,\ |J|\le L_0 L\}},\qquad
     r_{X,q}(d)=\inf_{c\in\mathbb R}\|P_1(V_{X,q}(d)-c\Phi)\| .
 \end{gathered}
$$
$L_0$ 为 07 的共同足大常数，故 $\|P_L\Phi\|\asymp h_X(L)$。这里乘了 $d$，采用 08 [小虚度读数 (1)][log]的分子规范。以 $1/2<\alpha\le\beta<3/4$ 为共同磁滑动幂，$\delta=\beta-1/2$。固定
$$
        0<\eta<\min(1/20,\ 3/4-\beta,\ \gamma),
$$
$\gamma$ 为 08 磁偶极余幂，可再缩小 $\eta$ 以留出上游图差。若不存在 $A,C<\infty$ 使
$$
                        r_{X,q}(d)\le C d^{-A}q^{-\eta},            \tag{1}
$$
则有实际切线 $X_i\to X$、$q_i\to\infty$、$d_i\downarrow0$ 满足
$$
     d_i^{-1}=q_i^{o(1)},\qquad q_i^\eta r_i\to\infty,
       \quad r_i=r_{X_i,q_i}(d_i).
$$
写 $c_i$ 为相应最佳实系数，令 $w_i=(V_{X_i,q_i}(d_i)-c_i\Phi_i)/r_i$。则
$$
    \boxed{\begin{aligned}
          \inf_{c\in\mathbb R}\|P_1(w_i-c\Phi_i)\|
                        &=\|P_1w_i\|=1,\\
             \|P_L w_i\|&\le C L^\eta h_{X_i}(L) \qquad(L\ge1).
    \end{aligned}}                                                  \tag{2}
$$
下标 $i$ 后常省略 $q_i,d_i$ 的下标。确实取 $d^i q^\eta r_{X,q}(d)>i$，因 $\|V_{X,q}(d)\|\le C h_X(q)\le C q^\delta$，必有 $d^{-1}=q^{o(1)}$。再固定这个 $d$，在所有不超过该 $q$ 的频率及所有切线上取 $q^\eta r_{X,q}(d)$ 的半近最大点。新 $q$ 仍满足上述条件。由固定正紧段界，$d\to0$，可取递减子列。放大低带 $L$ 倍时，$M,J$ 同时换单位，$S$ 不动。故 $1\le L\le q$ 时，
$$
  \inf_c\|P_L(V_{X_i,q}(d)-c\Phi_i)\|
          =h_{X_i}(L)\,r_{X_i^{[L]},q/L}(d)
          \le 2L^\eta h_{X_i}(L) r_i .
$$
在 $P_L$ 内比较 $L$ 与 $\min(2L,q)$ 的最佳系数，差至多 $C L^\eta r_i$。沿二幂相加得 (2)，至 $L=q$ 又得 $|c_i|/r_i\le C q^\eta$，更高带直接用普通范数。

## 未加角权的代价只是次幂

在同一列上有
$$
    \boxed{\quad
        \|\mathbf1_{\{M\le L_0 L\}} w_i\|
             \le q^{o(1)} L^\eta h_{X_i}(L)
                                  \qquad(L\ge1).
          \quad}                                                    \tag{3}
$$
这里 $q^{o(1)}$ 与 $L$ 无关。若 $L\ge q$, 已由上面的粗界得到。取 $M\le L_0q$。用 02 [角阶零点 (1)][zero]，正频 $e^{iqx}$ 在 $j$ 行，$|j|\ge3$，对参数 $s$ 有位于 $q-i\operatorname{sgn}(j)M$ 的 $|j|-2$ 阶零。负频取反射。只在 $\Re s\ge s_0/2,\ s_0=q\sqrt d$ 作最大模，除掉的因子是
$$
        \left(
        \frac{s-q+i\operatorname{sgn}(j)M}
             {s+q-s_0+i\operatorname{sgn}(j)M}
        \right)^{|j|-2}.
$$
边界模一。取 $s=s_0$，在此带模至多 $e^{-c\sqrt d (|j|-2)}$。被除的向量是
$\mu(e^{iqx})\mathcal I[(s^2+m^2)^{-1}]$ 的这一行，磁点项无此行。半平面上粗界为 $C(q+1+|s|)^K$，$K$ 固定，由 $s_0\ge1$、磁质量累计及 $\mu$ 收缩。对有限角截断先多除 $(1+s)^{K+2}$，在无穷半圆用除零后衰减，再令截断增大。这里按 02 稿的谱对角除法，$M$ 只在共同有界段内，圆半径趋无穷时先固定 $q$ 及角截断，故最大模回到 $s_0$ 的上盖不依赖截断。乘回 $s_0^2$ 及 $1/r_i$ 后，在
$$
              |S|\ge B_i=d^{-1/2}(1+\log q)^2
$$
的部分范数为任意 $q$ 负幂。剩余部分 $M\le L_0 L$ 时落入 $P_{B_iL}$。用 (2) 和滑动幂多付 $C B_i^{\delta+\eta}=q^{o(1)}$ 即得 (3)。普通能量负图没有因为这一损失提高图阶。

## 同一列上不损失的加权图

用 $a,b,k$，$2ab=M^2+k^2$，相位 $au+bv-ky$，$E=1+a+b$，外测度 $db\,dk/b$。令 $W_i=ib w_i$，按点型读。置 $\sigma=\delta+\eta<1/4$。对
$$
      \sigma<\lambda<1/4,\qquad
      (\beta+\eta)/2<s<1/2,\qquad l\ge4
$$
有
$$
 \boxed{\begin{aligned}
 \|(1+|J|)^{-\lambda} E^{-s}(1+b)^{-l} W_i\|&\le C,\\
                   \|E^{-s}(1+b)^{-l} W_i\|&\le q^{o(1)} .
 \end{aligned}}                                                     \tag{4}
$$
将 $|J|$ 按二幂求和，(2) 先给
$\|(1+|J|)^{-\lambda}\mathbf1_{M\le L}w_i\|\le C L^\sigma$ 于 $L\ge1$，再用 07 [剖面稿 (3)][profile] 的 $k$ 积分。第二行用 (3)。两式在稍减 $\lambda,s$ 后仍成立。以下另选
$$
                         1-\beta/2-s-\lambda>0 .                    \tag{5}
$$
这只须 $\eta$ 足够小，因 $1-\beta-\delta=3/2-2\beta>0$。

**用途。** [混合词和零面](weak-spin.md)将 (4) 第二行的代价全部放到有 $q$ 负幂的地方，接触去除则用首行及 (5)。[有限角检出](detection.md)只须按角平均后的真空波强紧。未经角平均的波在 (3) 中允许增长，不能直接套用原来的强紧性定理。

[record]: ../../../20261211-ising-c4-07-radial-comparison/pole/record.md
[sector]: ../../../20261211-ising-c4-07-radial-comparison/pole/sector.md
[zero]: ../../../20261211-ising-c4-02-entropy/front/angular.md
[mag]: ../../../20261211-ising-c4-02-entropy/front/coefficient.md
[dipole]: ../../../20261211-ising-c4-08-even-spectrum/screen/dipole.md
[log]: ../../../20261211-ising-c4-08-even-spectrum/screen/logarithm.md
[profile]: ../../../20261211-ising-c4-07-radial-comparison/pole/profile.md

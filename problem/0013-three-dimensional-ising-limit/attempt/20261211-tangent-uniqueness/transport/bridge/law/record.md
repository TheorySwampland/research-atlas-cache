# 偶短长度失败给出无纵导数的记录

Lacia，t16v，2026-12-12。固定题定三维最近邻临界 Ising 自由态。采用 08 [剖面楔 (1)–(2)](../../../../20261211-ising-c4-08-even-spectrum/ward/profile.md) 与[实空间投影 (5)](../../../../20261211-ising-c4-08-even-spectrum/screen.md)、02 [内部质量型](../../../../20261211-ising-c4-02-entropy/review/internal.md)、t16x [楔对偶 (1)](../../../../20261211-ising-kac-fold/modular/wedge.md)、07 [全扇区零壳排除](../../../../20261211-ising-c4-07-radial-comparison/massless/energy.md) 及各自候选前提。与 07 [磁记录 (5)–(8)](../../../../20261211-ising-c4-07-radial-comparison/pole/record.md) 不同，此处选择的是内部谱投影的算子范数，所选波无需真实场的先验表示。**目前仅取得同侧局域性。**

## 需要排除的列

去真空、取翻号偶。在每条实际切线的内部空间用 $M$ 表质量，$\mu$ 表概率，$\Lambda^2=\mu(x^2)$，写
$$
      P_L=\mathbf1_{M\le L},\qquad Q_h=\mathbf1_{\Lambda\le h},
                 \qquad d(h)=\sup_X\|Q_h P_1\| .
$$
若 $d(h)=O_\gamma(h^\gamma)$ 对每个 $0<\gamma<1/2$ 成立，则 06 [剪切判据 (1)–(3)](../../../../20261211-c4-06-exterior-response/jetcheck/cap.md) 中的 $s(h)$ 也有同一上盖。事实上质量 $M\asymp L\ge1$ 上的输入 $J_t[(1+M^2)^{-1}]$ 范数不超过 $C L^{-3/2}$，由剪切谱累积上盖即可。按[跨切线换单位](../../../../20261211-c4-06-exterior-response/limit/fiber.md)，$\|Q_h P_L\|\le d(hL)$，从而按二幂求和足够。这个条件也可由内部不确定度 $ \|Mv\|\|\Lambda v\|\ge\|v\|^2/2$ 推出，见末节。

固定 $0<\gamma<1/2$。若 $d(h)/h^\gamma$ 无界，则有 $h_i\downarrow0$、实际切线 $X_i$、各自内部实向量 $v_i$ 使
$$
 \boxed{\qquad
     Q_{h_i}v_i=v_i,\qquad
     \|P_1v_i\|=1,\qquad
     \|v_i\|=o(h_i^{-\gamma}),\qquad
     \|P_L v_i\|\le C L^\gamma\quad(L\ge1).
       \qquad}                                                     \tag{1}
$$
实性指原点楔模共轭在 $b,Y$ 表示内留下的内部共轭。确实该共轭保持 $M,\Lambda$ 及翻号，投影乘积的范数可用实向量逼近。取记录使
$d(h_i)/h_i^\gamma\to\infty$ 且它至少是 $[h_i,1]$ 上上确界的一半。选 $Q_{h_i}$ 内单位实向量使其 $P_1$ 投影范数至少 $d(h_i)/2$，再除以这一投影范数。对 $L\le h_i^{-1}$ 用 $\|P_LQ_{h_i}\|\le d(Lh_i)$ 即得 (1)。其余用总范数。

## 无纵导数的点波与锐时

用动量相位 $au+bv-ky$，$2ab=M^2+k^2$，$D=(a+b)/\sqrt2$，$E=1+D$。外测度取 $db\,dk/b$，固定常数吸入波的规范。在原点取 $W_i(b,k)=v_i$，其平移族记作 $W_i(p)$。则有
$$
 \boxed{\qquad
    \|E^{-s}(1+b)^{-m} W_i\|\le C_{s,m},
           \qquad (1/2+\gamma)/2<s<1/2,\quad m\ge 2 .
       \qquad}                                                     \tag{2}
$$
将动量换成 $P=(b-a)/\sqrt2$，则 $D^2=P^2+k^2+M^2$，$db/b=dP/D$。取固定实光滑紧支平面窗 $f$，积分一，令 $f_r(z)=r^{-2}f(z/r)$。在 $t=0$ 以该窗测试 $W_i$，得
$$
   w_{i,r}=\widehat f(rP,rk)v_i,\qquad
   \boxed{\quad
      \|E^\theta w_{i,r}\|\le C_{f,\theta} r^{-1/2-\gamma-\theta},
        \qquad
      \|e^{-D}w_{i,r}\|\ge c_f>0
      \quad}                                                       \tag{3}
$$
对 $0\le\theta<1/2-\gamma$、充分小的 $r>0$ 成立。

为核对 (2)，先对 $k$ 积分，所得平方权上盖为
$$
        C_s \sqrt b(1+b+M^2/b)^{1/2-2s}.
$$
在 $0<b\le1$，对 $M\le1$ 直接保留 $\sqrt b$，$M\ge1$ 各二幂段用 $4s-1>2\gamma$ 求和。大 $b$ 时先以 $M\le b$ 和 $M>b$ 分开，同样可积。可把 $s,m$ 略减，故高能尾一致消失。(3) 的上盖在 $M\le 1/r$ 直接对 $P,k$ 的半径 $\rho$ 用 $D\ge\rho$ 及 $2\theta<1$，积分至多 $C r^{-1-2\theta}$，再乘质量平方费用 $C r^{-2\gamma}$。在 $M>1/r$ 时每档至多 $C r^{-2} M^{2\theta-1+2\gamma}$。低能下盖在 $M\le1,\ |P|,|k|\le1$ 上由 (1) 及 $\widehat f(0,0)=1$ 得到。特别锐时波可在普通范数由任意窄时间平均一致逼近。

若 $f$ 支于单位盘，给定任意固定 $C_0>0$，在半径 $C_0 r$ 的同心真面圆盘上取真实自伴代数真空波的闭实空间 $V_{C_0 r}$。则
$$
      \boxed{\quad
         \operatorname{dist}(w_{i,r},V_{C_0 r})\ge c_f/2
                  \quad(r\text{ 充分小，所有 }i).
       \quad}                                                       \tag{4}
$$
确实逼近者可投至中心化翻号偶，投影保持闭实空间，范数不超过 (3) 中 $\theta=0$ 的上盖加常数。若距离小于所写界，将其与原波都乘 $e^{-D}$，08 投影 (5) 给逼近者至多 $C r^{p'-1/2-\gamma}$，其中 $p'>1$。与 (3) 矛盾。给定 $r$，若原列或子列强收敛且极限在真实圆盘内，亦可在极限切线上直接用 (3) 及 08 投影 (5) 反证。

## 同一侧的完整磁词

固定任意长度的时空磁词 $B_i$，每个光滑紧支实窗都与原点严格类空，并且全部紧含在 $u<0$，或全部紧含在 $u>0$。不要求不同窗之间类空。则
$$
       \boxed{\qquad
        \langle W_i,B_i\Omega\rangle-
                     \langle B_i^*\Omega,W_i\rangle\to0 .
       \qquad}                                                     \tag{5}
$$
同样适用于相应同一剖面楔中任意有界元，只须两枚真空腿在 $\operatorname{Dom} E^s(1+b)^m$ 的图一致有界。以下给出后者的证明。

若全部在 $u<0$，对每一窗内点 $(u,v,y)$ 有 $v+y^2/(-2u)>0$。故存在实光滑有界剖面 $g$，在原点一邻域严格等于某个正数 $c$，使所有点满足
$$
              v+(y-z)^2/(-2u)>g(z)\quad(z\in\mathbb R).
$$
在该小邻域外可将 $g$ 迅速降至充分负的常数。于是整个 $B_i$ 所属一侧是 $W_g$。先在 $u=0$ 以实横窗 $f_0$ 和实纵窗 $h$ 涂抹 $W_i$，前者支在上述平台，后者支在 $v<c$ 且积分零。此波
$$
                 w=\widehat h_+(b)\widehat f_0(k)\,v_i
$$
为普通向量，属于平直反楔 $\{u>0,\ v<c\}$ 的标准实空间。这只需半圈延拓，移回 $c=0$ 后在 $\log b$ 的下半条带上作虚推进，另一边的负频取共轭。对闭条带，零频一阶消失和高频分部快降给图范数上盖，$v_i$ 的内部实性给 Tomita 不动式。

按 08 剖面楔，$e^{iH_{g-c}} w$ 属于 $W_g$ 的对楔标准实空间。这里 $H_{g-c}=b\mu(g(Y+\cdot)-c)$。在 $Y$ 属于横窗支撑时
$$
        |\mu(g(Y+\cdot)-c)|\le C\Lambda^2,
$$
由 Taylor、质心零及有界二阶导数即可。因此
$\|(e^{iH_{g-c}}-1)w\|\le C_{g,h,f_0} h_i^2\|v_i\|=o(1)$。与 $W_g$ 侧的有界测试配对即得 (5) 的涂抹版本。

取 $\rho$ 为支在 $(-1,-1/2)$ 的实光滑概率密度，以
$$
          h(v)=\epsilon^{-1}\rho(v/\epsilon)-R^{-1}\rho(v/R)
$$
先送 $i\to\infty$，再送 $\epsilon\downarrow0,R\to\infty$。同时把 $f_0$ 换成平台内实光滑近似单位。由 (2) 的统一尾和小 $b$ 可积估计，上述涂抹在 (2) 的负图中一致逼近 $W_i$，故撤回纵横窗。$u>0$ 的情形使 $c<0$，取 $h$ 的反射，互换两楔。对磁词可用 07 [剖面稿末节](../../../../20261211-ising-c4-07-radial-comparison/pole/profile.md#磁词) 的单侧谱截断再平移磨光，在两枚真空腿的固定正图中一致逼近，得到 (5)。相同论证也可在 (5) 中对源作固定平移并保留支撑余量。

这一步不提供两组分居 $u>0$ 和 $u<0$ 的乘积。每条切线的两侧分别给 (5)，并不能因此断言它对混合词成立。

## 不确定度下盖的充分性

若翻号偶去真空空间上 $\|Mv\|\|\Lambda v\|\ge\lambda\|v\|^2$，$0<\lambda<1$，则 $d(h)\lesssim_\lambda h^\lambda$。这里只用 02 [最低谱带末节](../../../../20261211-ising-c4-02-entropy/loss/ground.md#正交补的短长度上界) 的微分方法。取 $u=P_1u,\ \|u\|=1$，$v=e^{-x\Lambda^2}u$，$F(x)=\|v\|^2$。内部质量型的有界光滑函数演算给
$$
        \|Mv\|^2=\Re\langle M^2u,e^{-2x\Lambda^2}u\rangle
                                      +4x^2\|\Lambda v\|^2 .
$$
可先把长度截断再作图极限，径向梯度 $2x\Lambda e^{-x\Lambda^2}$ 有界。于是
$$
  \lambda F(x)
       \le (4x)^{-1}\|Mv\|^2+x\|\Lambda v\|^2
       \le (4x)^{-1}-xF'(x).
$$
从一积到 $x$ 得 $F(x)\le C_\lambda x^{-\lambda}$，取 $x=h^{-2}$ 即可。这里不要求一阶径向生成元自伴，也不要求任何振子的低谱先验分解。

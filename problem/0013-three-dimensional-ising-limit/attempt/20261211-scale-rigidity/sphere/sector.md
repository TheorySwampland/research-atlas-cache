# 带边余项和趋向切线的复参数

本页直接采用 10 [特征线 (2)–(8)][flow]，已顺核方程符号、位置强上盖和积分方向。取本端[水平指数矩 (1)–(3)](tube.md)、[带边磁幅度的点波谱](edge.md#用两根水平动量支付高质量)及各自候选输入。10 的特征线已经去掉[带边导数 (2)](edge.md)中的能量要求。下面再使用一次角平均，允许复参数切向接近管边。这是为[分频检验](packet.md)准备的。

固定任一实际切线，$K(1)=1$。$v$ 是 $B=A+Q$ 的递增非真空单位首态，$Bv=\lambda v$，$p=|\mathbf P|$，$P=P_1$，$u_t=e^{-tA}\xi(0)$。置
$$
  H(\theta,t)=\langle u_t,e^{\theta P}v\rangle,\qquad
   a=\lambda/2,\quad \delta=\beta-1/2,\quad \gamma=1-\delta=3/2-\beta .
$$
$\beta<3/4$ 是统一滑动磁上幂。由首谱的统一严格隙，$a$ 在 $(1/2,\infty)$ 的固定紧段。$b(X)$ 指 10 [特征线 (1)][flow]的连续带边系数。

## 径向检验

当 $1/2\le\Re\theta<1$ 时，有
$$
 \boxed{\qquad
     |\langle U,e^{\theta P}v\rangle|
                  \le C\|U\|(1-\Re\theta)^{1/2-a}
                          \qquad(U\text{ 水平径向}).
       \qquad}                                                      \tag{1}
$$
把 $e^{\theta P}$ 在转动方向平均成 $I_0(\theta p)$，其中 $I_0(z)=\int_{-\pi}^{\pi}e^{z\cos x}dx/(2\pi)$。由[指数矩稿 (2)](tube.md)，去掉 $e^{2p}$ 后的代价为
$\int_{p\le L} e^{2p}d\langle v,E_p v\rangle\le C L^\lambda$，$L\ge1$。而 $|I_0(\theta p)|\le C e^{p\Re\theta}(1+p)^{-1/2}$，故取平方后在每一档多一整幂，得 (1)。此处需要 $\lambda>1$，也正因此常数可在全体实际切线上统一。

10 的 $R(\theta,t)=\langle Q u_t,e^{\theta P}v\rangle$ 确实可用 (1)，因为 $Q,u_t$ 均水平旋转不变，且 $\|Q u_t\|\le Ct^{1-\beta}$。因此[特征线 (1)][flow]的误差幂可以提高到 $\gamma$。具体地在固定闭内扇区中有
$$
        (1-\theta^2)^a H(\theta,0)
                    = b(X)+O_\omega(|1-\theta|^\gamma).            \tag{2}
$$
将 10 的式 (5) 上盖换成 $C_\omega |q|^{-1/2}t^{1-\beta}$，沿其 (6) 用相同分段积分即得。内扇区任意固定阶的 $(1-\theta)\partial_\theta$ 也有此误差。若 $b(X)=0$ 且 $\lambda\le2\beta$，则 $H(\theta,0)$ 本身为 $O_\omega(|1-\theta|^{3/2-2\beta})$，趋于零。仅从真实平移的正配对还不能排除此情形。

## 扩大至抛物线宽度

对 $R\ge2,\ z=1+iy,\ y\in\mathbb R$，$0\le h\le1/4$，有某个固定整数 $N$ 使
$$
 \boxed{\quad
  \left| R^{-a} H(1-z/R,h/R)- b(X)[2(z+h)]^{-a}\right|
                \le C R^{-\gamma}(1+|y|)^N .
       \quad}                                                       \tag{3}
$$
实部固定为一只为简化。无须假设 $h_n$ 的上界，$h$ 与角频率无关。

先设 $|y|\le c\sqrt R$，$c>0$ 充分小，$R$ 足够大。用 10 的解析坐标
$$
      q^2=(\theta^2-1)/2-\log\theta,\qquad
      q_\circ=q(1-z/R)=z/R+O(|z|^2/R^2).
$$
令 $t_0=h/R$，$s=(q_\circ^2-t_0^2)^{1/2}$ 取正实部分支。因 $\Re q_\circ\ge 3/(4R)$，根的实部至少 $\sqrt{(\Re q_\circ)^2-t_0^2}\ge c_1/R$。故 $|s|\asymp |z|/R$，且 $|s|^2\le C(c^2+R^{-1})/R$。从 $t_0$ 走到小固定 $T$，令
$$
     q_s(t)=(s^2+t^2)^{1/2},\qquad
     Y_s(t)=(q_s(t)+t)^a H(\theta(q_s(t)),t).
$$
$\Re q_s(t)$ 随 $t$ 非减。在 $t\le2|s|$ 时，$|q_s|\le C |s|$，从而 $1-\Re\theta(q_s)\ge c_2/R$，因为二次误差可按上式吸收。$t\ge2|s|$ 时 $\Re q_s\asymp t,\ q_s=t+O(|s|^2/t)$。全段可使用 10 [特征线 (4)][flow]。没有把宽扇区边界上的常数当作统一常数。

在 $t\le2|s|$ 上，(1) 使该稿 (4) 的非齐次项至多
$$
          C |s|^a R^{a-1/2} R\,t^{1-\beta}.
$$
积分代价至多 $C R^{-\gamma}|z|^{a+2-\beta}$，$s=0$ 的参考枝在同一段至多付 $C|s|^\gamma$。在 $2|s|\le t\le T$ 上，按 (1) 及 $q$ 在 $t$ 附近的 Cauchy 导数界，两份非齐次项的差至多
$$
                        C|s|^2 t^{-2}t^{1/2-\beta}.
$$
可积代价为 $C |s|^\gamma$。解析有界系数 $B(q)$ 在对应区间下限从零改到 $t_0$ 的代价为 $O(t_0)$，而 $q_s$ 换成 $t$ 的积分代价为 $O(|s|^2\log(2/|s|))$。固定上端的误差为 $O_T(|s|^2)$。故由同一变常数式
$$
          Y_s(t_0)=2^{-a} b(X)+O(R^{-\gamma}|z|^{N_0})
$$
对某个固定 $N_0$ 成立。最后 $R(q_\circ+t_0)=z+h+O(|z|^2/R)$，实部为正，且两项模可比，得 (3) 在此段的结论。

对 $|y|>c\sqrt R$，只需对左端使用任意固定幂的 $R$ 上盖。点波对水平动量的某个负图一致有界，见[带边导数稿](edge.md#用两根水平动量支付高质量)，$e^{(1-z/R)P}v$ 的相应正图范数按[指数矩 (2)](tube.md)有固定幂上盖，与 $y$ 无关。取 $N$ 充分大即可。这也包含剩下的有界 $R$。

[flow]: ../../20261211-ising-c4-10-replica-coupling/orbit/flow.md

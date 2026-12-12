# 偏置重叠的尖锐上界

承接[单站预测](offset.md)与[谱斜率](slope.md)。假设原模型全部二点切线径向，采用[重叠谱稿](rigidity.md)的紧性和尺度界。两次共享 $\sigma$、独立重取 $\tau$ 的线性预测的交叉量为
$$
             A(t)=E[(\Pi_t\sigma_0)(\Pi_t'\sigma_0)]/t ,
$$
其中 $\Pi_t$ 投到 $\sigma_x(\tau_x+\sqrt t)$ 的闭线性张成。记 $K$ 的分布为原格谱 $g(k)d_*k$，$u=(g*g)/g$。则
$$
 \limsup_{t\downarrow0} A(t)
    \le \limsup_{t\downarrow0}\Pr(u(K)\le t)/t
    \le 4/\pi^2 .                                                 \tag{1}
$$
若上盖 $4/\pi^2$ 被其中任一项达到，则存在库仑二点切线。反之库仑切线使两项都取等。因此若采用[排除库仑切线的论证](../rigidity/upper.md)，两项都严格小于 $4/\pi^2$。此处没有假设原格标量收敛。

## 比较任意幂谱

对一条径向切线谱 $s$，记
$$
 b_s=s*s,\quad u_s=b_s/s,\qquad U_s(r)=\int_{|k|\le r}s(k)d_*k .
$$
对 $3/2<\alpha\le2$ 和任一单位向量 $e$ 定义
$$
 I_\alpha=\int_{\mathbb R^3}|p|^{-\alpha}|e-p|^{-\alpha}d^3p,\qquad
 k_\alpha=\frac{3-\alpha}{4\pi} I_\alpha .
$$
这是 $s(r)\propto r^{-\alpha}$ 时 $u_s(r)/U_s(r)$ 的常值。$k_\alpha$ 随 $\alpha$ 严格下降，见[单站预测稿 (8)](offset.md)，且 $k_2=\pi^2/4$，由[两条零质量腿的卷积](slope.md)得 $I_2=\pi^3$。

设 $a_s(r)=-d\log s(r)/d\log r$。对整条谱有如下比较，任一处取等都要求整条谱正比于 $r^{-\alpha}$。

* 若 $a_s\le\alpha$ 处处成立，则 $u_s/U_s\ge k_\alpha$ 处处成立。
* 若 $\alpha\le a_s\le 2$ 处处成立，则 $u_s/U_s\le k_\alpha$ 处处成立。

首条可无条件取 $\alpha=2$，由径向 Stieltjes 表示即有 $a_s\le2$。第二条只在具有相应的逐点斜率下界时使用，滑动尺度幂界本身未给出这项假设。

## 反演和球平均

固定比较半径 $R$，令 $h(r)=r^\alpha s(Rr)/s(R)$，$h(1)=1$。以 $\nu$ 表示 $\mathbb R^3$ 上概率密度 $|p|^{-\alpha}|e-p|^{-\alpha}/I_\alpha$，写 $r=|p|,v=|e-p|$。另以 $\pi_\alpha$ 表示 $(0,1)$ 上概率密度 $(3-\alpha)r^{2-\alpha}$。缩放变量得
$$
 \frac{u_s(R)}{k_\alpha U_s(R)}
                 =\frac{E_\nu[h(r)h(v)]}{E_{\pi_\alpha}h(r)}.         \tag{2}
$$
置 $\delta=2-\alpha\ge0$、$m(v)=\max(1,v^{-\delta})$。对 $(0,1)$ 上非负非增的 $f$，有
$$
 2 E_\nu[\mathbf1_{r<1} f(r)]
 \le 2 E_\nu[\mathbf1_{r<1} f(r)m(v)]
 \le E_{\pi_\alpha} f(r).                                         \tag{3}
$$

先比较总质量。关于单位球反演 $p\mapsto p/|p|^2$，$v$ 变成 $v/r$。Jacobian 为 $r^{-6}$，故
$$
 \nu(r>1)=E_\nu[\mathbf1_{r<1} r^{-3\delta}].
$$
$r,v$ 的交换保持 $\nu$，因而
$$
 \begin{aligned}
 E_\nu[\mathbf1_{r<1}(m(v)-1)]
 &=E_\nu[\mathbf1_{r,v<1}(r^{-\delta}-1)]\\
 &\le \tfrac13 E_\nu[\mathbf1_{r<1}(r^{-3\delta}-1)]
  =\tfrac13(\nu(r>1)-\nu(r<1)).
 \end{aligned}
$$
所以 $2 E_\nu[\mathbf1_{r<1}m(v)]\le1$，在 $\delta>0$ 时严格。其次，$r<1$ 部分的加权径向分布相对 $\pi_\alpha$ 的密度正比于
$$
 \frac{1}{2r}\int_{1-r}^{1+r}\max(z^{1-\alpha},z^{-1})\,dz .
$$
这由三维球面积分直接换元得到。被积函数严格凸，所以该对称区间平均随 $r$ 严格增加。它同非增函数 $f$ 的协方差非正，得 (3)。若 $f$ 不恒定且可积，最后一步严格。无界时可先截断或直接用两份独立样本的差积。

## 两个方向的证明

若 $a_s\le\alpha$，则 $h$ 非减。取 $f=(1-h)_+$，在 $r\ge1$ 它消失。由
$$
 h(r)h(v)\ge1-f(r)-f(v)
$$
和 (3)，(2) 的分子至少为分母。若 $h$ 在 $(0,1)$ 非常数则严格。若此处恒为一而 $h$ 在外部更大，原分子也严格大于一。

若 $\alpha\le a_s\le2$，则 $h$ 非增，且 $h(v)\le m(v)$。取 $f=(h-1)_+$，它也只支于 $r<1$，并由 $m$ 的界可积。利用
$$
 h(r)h(v)\le1+f(r)m(v)+f(v)m(r)
$$
和 (3)，得到反向，等号同理。

## 传回原格的预测

对任一 $t\downarrow0$，如[单站预测稿](offset.md)选 $R$ 满足 $t/v_R\to a\in(0,\infty)$，抽至谱切线 $s$。由[谱斜率](slope.md)，$u_s$ 在正轴严格递增，故
$$
       \frac{\Pr(u(K)\le t)}t
       \longrightarrow a^{-1} U_s(u_s^{-1}(a)) \le 1/k_2 .
$$
第一步正是单站稿最后的有界球支配积分，此处不需要纯幂假设。等号要求该切线为库仑谱。又
$$
        A(t)=\int_0^\infty
           \frac{2z}{(1+z)^3}\,\frac{\Pr(u(K)\le tz)}{tz}\,dz ,
$$
权为概率密度且被平均的量一致有界，立得 (1)。若存在库仑切线，则沿产生它的半径列取 $t=v_R$，对每个固定 $z>0$，上式中的比例均趋于 $1/k_2$。故两项都达到上界。

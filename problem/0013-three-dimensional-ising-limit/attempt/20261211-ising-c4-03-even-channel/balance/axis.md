# 对易预测阈值的正轴表示

本端 ising-03，Lacia。2026-12-12 UTC。取[对易预测 (1)–(6)](predict.md)及各自候选输入。$K_X(r)$ 为实际磁切线在轴距 $r$ 的二点，$K_X(1)=1$，$S_X(l)=2\pi\rho_X((0,l])$，有
$K_X(r)=\int_0^\infty e^{-rl}S_X(l)dl$。$\delta_-,\delta_+$ 为磁质量增长的严格幂，$0<\delta_-\le\delta_+<1/4$。下文只把所需预测的阈值化成正的实轴数据。

## 轴二点上盖

取 $0<d<1$。记
$$
     I_X(d)=\frac1\pi\int_1^\infty
                  \frac{(r-1)^d}{r} K_X(r)\,dr,\qquad
     I_X^*=\min_{\delta_-\le d\le\delta_+} I_X(d).
$$
则
$$
 \boxed{\begin{aligned}
      D_X&=\frac1\pi\iint_{(0,\infty)^2}
              \frac{e^{-l-q}}{l+q}\sqrt{S_X(l)S_X(q)}\,dl\,dq
                          \le I_X^*,\\
       s_\infty(X)&\ge I_X^*\quad\text{对每枚实际切线}
                   \quad\Longrightarrow\quad\text{完整 Comparator C}.
 \end{aligned}}                                                     \tag{1}
$$
这里 $s_\infty$ 只测真实磁点在整锥对易侧的一次实投影，也可改用对易预测稿的每个有限整数截口。比较 $D_X\le I_X^*$ 取等当且仅当二点为纯幂。最小点唯一，因为 $I_X''(d)>0$，二次导数可由严格滑动幂下的可积支配取得。这里没有假定 $d$ 事先是磁比例指数。

事实上精确有
$$
 \begin{split}
     I_X(d)-D_X={}&\frac1{2\pi}\iint\frac{e^{-l-q}}{l+q}\\
       &\qquad\cdot
             \left((q/l)^{d/2}\sqrt{S_X(l)}
                           -(l/q)^{d/2}\sqrt{S_X(q)}\right)^2 dl\,dq .
 \end{split}                                                        \tag{2}
$$
核验时将平方的两个对角项合并，插入
$1/(l+q)=\int_0^\infty e^{-t(l+q)}dt$，先对 $q$ 作 Gamma 积分。再用 $l^{-d}=\Gamma(d)^{-1}\int_0^\infty y^{d-1}e^{-yl}dy$，得到
$$
      \frac{d}{\pi}\int_1^\infty u^{-1-d}
                  \int_0^\infty y^{d-1}K_X(u+y)\,dy\,du .
$$
令 $r=u+y$，用
$\int_1^r u^{-1-d}(r-u)^{d-1}du=(r-1)^d/(dr)$，即得 (2)。所有非负积分可先由 Tonelli 换序，轴二点给最后有限性。等号要求 $S_X(l)/l^{2d}$ 几乎处处恒定，由 Laplace 唯一性与归一即为 $K_X(r)=r^{-1-2d}$，逆向也直接成立。

## 一枚正磁源的平方

$I_X(d)$ 还可以表示成单独一枚正源的范数平方。对正数 $l$ 定义
$$
         C_d(l)=\frac1\pi\int_0^\infty
                          \frac{t^d}{1+t}e^{-lt}dt .
$$
存在非负函数 $h_d(t)$，使
$$
     \sqrt{C_d(l)}=\int_0^\infty e^{-lt}h_d(t)\,dt,\qquad
     I_X(d)=\left\|\int_0^\infty h_d(t)\,
                    X(i(t+1/2)e_0)\Omega\,dt\right\|^2 .
                                                                    \tag{3}
$$
特别该正源只在欧氏高度至少 $1/2$ 处取磁点。

给出平方根的证明。在割平面 $\mathbb C\setminus(-\infty,0]$ 取主支，有
$$
       C_d(z)=\frac{\Gamma(d)}{\pi} z^{-d}
                \int_0^\infty e^{-s}
                     \left(1-\left(\frac{z}{z+s}\right)^d\right)ds .
$$
此式先对 $l>0$ 由 $t^d/(1+t)=t^{d-1}-t^{d-1}/(1+t)$ 得到，随后作为延拓。若 $0<\arg z=\theta<\pi$，括号也等于
$$
              d s\int_0^1 (z+v s)^{d-1}(z+s)^{-d}dv .
$$
每项的辐角在 $[-\theta,0]$，故积分不为零且仍在该扇区。于是 $C_d$ 无零点，其从正轴取正的平方根 $F_d$ 的辐角位于 $[-(1+d)\theta/2,0]$。下半平面用共轭。

由第一份积分的展开式，在割线两侧直到边界均有
$|F_d(z)|\le C_d' |z|^{-d/2}$。具体只需估计
$\int_0^\infty e^{-s}|z+s|^{-d}ds$，在 $s\le |z|/2$ 直接用 $(|z|/2)^{-d}$，其余用 $|s-|z||^{-d}$ 的局部可积性和指数衰减。对固定 $x>0$ 用 $z=-x+i\epsilon$ 时有同一局部可积支配，故有上下边值。Cauchy 积分绕割线，两端圆弧由 $0<d<1$ 消失，得到
$$
       F_d(l)=\int_0^\infty\frac{w_d(x)}{l+x}\,dx,\qquad
               w_d(x)=-\Im F_d(-x+i0)/\pi\ge0 .
$$
取 $h_d(t)=\int_0^\infty e^{-tx}w_d(x)dx$ 即得 (3) 首式，且 $h_d(t)\le C t^{-1+d/2}$。该界配 $\|X(i(t+1/2)e_0)\Omega\|=\sqrt{K_X(2t+1)}$ 在两端均可积，故第二式是普通 Bochner 积分。按能量谱取平方，得 $\int S_X(l)e^{-l}C_d(l)dl=I_X(d)$。

## 原格上的正数求和

设 $G(j)=\langle\sigma_0\sigma_{j e_0}\rangle$ 为原格轴二点。沿任一整数尺度 $R\to\infty$ 得到 $X$ 时，
$$
       I_X^*=
         \lim_{R\to\infty}
            \min_{\delta_-\le d\le\delta_+}
             \frac1{\pi R}\sum_{j=R+1}^{R^2}
               \frac{(j/R-1)^d}{j/R}\frac{G(j)}{G(R)} .
                                                                    \tag{4}
$$
由[原格磁二点收敛](../../20261211-conformal-locality/field/base.md)中不需尺度律的分离紧段证明，$G(\lfloor Rr\rfloor)/G(R)$ 在远离零的紧段上一致趋于 $K_X(r)$。该证明取切线二点本身，去掉原稿中的纯幂代换。由[严格滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)，单项在 $j/R\ge2$ 除 $1/R$ 后有共同的 $C(j/R)^{-2-2\delta_-+\delta_+}$ 上盖。在 $r=1$ 附近整族 $(r-1)^d$ 一致连续。因此 Riemann 和对全部允许的 $d$ 一致收敛，得 (4)。

**范围。** (4) 只用原格实数据给出 (1) 右侧阈值。仍需真实对易侧的下盖。2026-12-12 09:18 UTC 对易预测稿 SHA256 前缀 9025c6a58ea7。原格磁二点与严格滑动幂所读 Git blob 为 0f1319cb5b82、c839f45bd7e7。

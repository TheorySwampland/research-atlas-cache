# 低质量磁波的一次转动图

ising-max-10，Lacia。沿用[质量带 (1)](band.md)及所有上游，另用 02 [任意横窗 (1)](../../20261211-ising-c4-02-entropy/pencil/profile.md)（775329670c10，按勘误后的主证）和[质量型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)。取每一条实际磁切线的同一增广网。记 $V_s=I[(1+m^2/s^2)^{-\ell}]$，$\ell\ge1$ 固定整数，$D_q=(q^2+M^2)^{1/2}$，$\mathcal J=MS$，$h(s)=\sqrt{K_X(1/s)/s}$。以下的 $\epsilon>0$ 任意小，常数可依赖。未取得 $\epsilon=0$。

## 横频环带

若 $g$ 是 Schwartz 函数，$\widehat g$ 支于固定离零紧带，则对任意 $p\ge0$ 有
$$
 \boxed{\quad
    \|D_q (1+q|\mathcal J|/D_q^2)^p\,\mu(g(qx))V_s\|
                     \le C_{p,\epsilon,g}\, q\,(q/s)^\epsilon h(s)
                                    \qquad (0<s\le q).
       \quad}                                                       \tag{1}
$$
常数在固定带的光滑族上可取有限阶半范数。特别 $p=1$ 控制 $D_q^{-1}\mathcal J$，$p=1/2$ 控制 $|\mathcal J|^{1/2}$。注意 $q$ 为一份频带的中心尺度，此处不读单个横频。

只要证明 $q=1$。按 $X^{[q]}=\sigma_{-\log q}X$ 换单位，$M,\mathcal J$ 分别变成原来的 $1/q$ 倍，$V_s$ 的系数变换用 $h_X(s)=h_X(q)h_{X^{[q]}}(s/q)$。置 $D=D_1$，$w=\mu(g)V_s$。质量型的双交换子及磁源给
$$
          \|D w\|\le C_g h(s) .
$$
例如先对实窗，$\|M V_s\|\lesssim s h(s)$，剖面的质量梯度模至多 $\|g'\|_\infty$，通过实相位的质量型二次式再取差就有该界。另有固定 $a,c>0$ 使
$$
               \|D^{1+a}w\|\le C_g s^{-c} h(s) .                     \tag{2}
$$
将 02 任意横窗 (1) 在 $X^{[s]}$ 上以 $z=1$、例如 $r=2/3$ 使用，横窗换为 $g(\,\cdot\,/s)$，只付有限阶 Schwartz 半范数的固定幂，换回用 $1+M^2\le1+M^2/s^2$。可取 $a=1/3$。

对二幂 $B\ge1$，$R\ge2$，记
$P_{B,R}=\mathbf1_{B\le D<2B,\ R\le |\mathcal J|/B^2<2R}$。由[质量带 (1)](band.md)
$$
              B\|P_{B,R} w\|\le C_{N,g} (B/s)^{c'}R^{-N} h(s) ,
$$
$c'$ 与 $N$ 无关，吸收了 $h(s)^{-1}\lesssim s^{-\delta_+}$。取任意 $\eta>0$，在 $R>(B/s)^\eta$ 选 $N$ 使 $\eta(N-p)>c'+1$，则对 $B,R$ 合计的 (1) 左边至多 $C h(s)$。在余下区域，按正交性只需估计
$$
               C s^{-p\eta}\|D^{1+p\eta} w\|
                  \le C' s^{-p\eta(1+c/a)} h(s)
                                \qquad(p\eta\le a),
$$
用 (2) 与一阶图插值。选足够小的 $\eta$ 得 (1)。

## 普通横窗

对任一 Schwartz $g$ 和 $0<s\le1$ 有
$$
    \boxed{\quad
      \|D^{-1}\mathcal J \mu(g)V_s\|+
      \||\mathcal J|^{1/2}\mu(g)V_s\|
                              \le C_{\epsilon,g} s^{-\epsilon} h(s).
            \quad}                                                 \tag{3}
$$
常数项可加。将 $g$ 按二幂横频分片，$q\ge1$ 的 $g_q(qx)$ 在 $g_q$ 的固定半范数下任意快降，用 $D_q/D\le q$ 及 (1) 求和。$s\le q<1$ 时半范数为 $O(q)$，$D_q/D\le1$，同样可和。剩余取频率 $\lesssim s$ 的一整段，在 $X^{[s]}$ 上直接用 02 任意横窗 (1)，换去的横窗有共同的 Schwartz 上盖。事实上缩放到单位频率后是 $\widehat g(s\,\cdot)$ 乘固定紧窗再乘 $s$。在该单位上 $D^{-1}\mathcal J$ 的原量由新单位下 $(1+(M/s)^2)^{-1/2}\mathcal J/s$ 控制。半阶由一阶质量图和负一次质量转动图用联合谱 Cauchy 即得。绝对求和后用闭性。

如需横向放大 $g(x/R)$，$R\ge1$，有同样 (3) 而常数可与 $R$ 无关。频带 $q\ge s$ 的固定半范数为 $O_N(qR(1+qR)^{-N})$，可和。$sR\le1$ 时的低频片照旧。$sR>1$ 时可直接把整份 $g(\,\cdot\,/(sR))$ 放到 02 任意横窗 (3) 及补矩论证，那里整合只需低频带，故先乘固定低频截断，余段按上面以 $q\gtrsim s$ 作环带和，$q\asymp s$ 的少数带可用 02 (1)。

## 乘积与适用范围

按 07 [乘积递推 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近) 及 t16w [转动支撑 (4)](../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质)中列出的奇扇区链式前提，(3) 对固定有限个 $\mu(g_i)$ 的固定多项式仍成立。具体 $D^{-1}\mathcal J$ 的链式中单次项是 $D^{-1}\mathcal J\mu(g_i)V_s$ 被其余乘子左乘，各乘子在 $D$ 图和反对偶连续。二次项是[内部标量 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md)的共同谱乘法，模由 $\sup|x g_i' g_j'|$ 和零、一次范数控制，$V_s$ 自身转动为零。加回一阶质量图即得半阶结论。固定横向放大可逐窗独立，二次项仍一致。没有把多项式常数对次数取一致，也没有对长度平方的无界剖面作相同断言。

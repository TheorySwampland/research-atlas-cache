# 全部频率上的同一个投影

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。沿用[旋转与 Mellin 变换](rotation.md)以及[实轴导数](derivative.md)的假设与约定。这里给 $\widehat H-\widehat K$ 一个逐频率非负下盖，并在积分时利用所有频率共用的实向量。未用角联络的额外域条件。$M$ 只在引用上游时表示物理质量。

## 结论

令 $z=3/2+i\xi$，$\xi$ 为实数，$\gamma=|\Gamma(z-1)|$。有
$$
  \boxed{\quad
   \widehat H(\xi)-\widehat K(\xi)\ \ge\
   \gamma^{2}\delta\,\frac{32\xi^{2}(\xi^{2}+1/4)}
           {3(\xi^{2}+9/4)^{2}(3/2+\sqrt{1+\xi^{2}})^{2}} .
     \quad}                                                         \tag{1}
$$
另有某个同一实数 $\beta$ 使
$$
 \boxed{\quad
     \widehat H(\xi)-\widehat K(\xi)\ \ge\
        \gamma^{2}\delta\,\frac{7(\xi^{2}+1/4)}{15(\xi^{2}+25/4)}
                             \left|\beta-\frac4{z-3}\right|^{2}.
     \quad}                                                         \tag{2}
$$
这两项分别成立，不可直接相加。若 $\delta>0$，(2) 配[旋转稿 (6)](rotation.md)及 $P_{+}(0)=0$ 给
$$
                         B>0.324\,\delta .                          \tag{3}
$$

## 频率之间的联络

令 $A_{z}=\mathcal F_{z}/\Gamma(z)$，$Q=t\partial_{t}$，$t\in(0,1)$。更精确地，在 $\Re z>1/2$ 存在一份 $L^{2}(dt;\mathcal N)$ 值全纯函数，延拓旋转稿在 $\Re z>3/2$ 定义的 $A_{z}$，并且
$$
                     (Q+z)A_{z}=\mathfrak b                         \tag{4}
$$
在 $(0,1)$ 的分布意义成立，右侧与复参数无关。要证明此式，先在 $\Re z>3/2$ 对[旋转稿 (4)](rotation.md)中的 $f(R,tR)$ 作 $R$ 的 Mellin 变换。$Hf$ 在此坐标为 $R\int_{1}^{\infty} f(Ru,tR)\,du$，故
$$
       A_{z}=A_{z+1}+J_{z} A_{z+1},\qquad
       (J_{z}a)(t)=\int_{1}^{\infty} u^{-z-1}a(t/u)du .
$$
例如 $a\mapsto a(t/u)$ 的二次范数至多乘 $\sqrt u$，故 $\|J_{z}\|\le(\Re z-1/2)^{-1}$，绝对换序也由同一估计。对 $R$ 分部积分同旋转稿。又 $(Q+z)J_{z}=1$，可将 $J_z$ 写成 $t^{-z}\int_{0}^{t}v^{z-1}a(v)dv$ 即得。故 $(Q+z)A_{z}$ 周期为一。与任一紧支光滑 $t$ 测试及固定角向量配对，它在 $2\le\Re z\le3$ 的增长至多是多项式乘 $e^{\pi|\Im z|/2}$，与旋转稿证明 (5) 一样只能为常量。这给 (4)。用递推右侧作定义，得到开半平面 $\Re z>1/2$ 上的全纯延拓，等式仍然成立。延拓及其在 $3/2$ 线上的几乎处处值与原二次极限相同。

还可从任一点还原全部值，
$$
       A_{z}=A_{w}+(w-z)J_{z} A_{w},\qquad
                         \Re z,\Re w>1/2 .
$$
两边之差被 $Q+z$ 湮灭，故为常向量乘 $t^{-z}$，平方可积性使之为零。$\mathfrak b$ 在复合反射给出的实结构下为实，因为可取正实 $z$。本页所用的是横反射偶部，给各式加上标 $e$ 即可。

## 强迫项

按[旋转稿 (6)](rotation.md)，令
$$
       E_{z}=A_{z}^{e}-\frac{tc}{z-3},\qquad z=3/2+i\xi .
$$
则
$$
     \widehat H-\widehat K=2|\Gamma(z)|^{2}\|E_{z}\|^{2},\qquad
       (Q+z)E_{z}=\mathfrak b^{e}-tc-\frac{4tc}{z-3}.                \tag{5}
$$
右边前两项都为实分布。频率等式由延拓可在每个 $\xi$ 读出。换 $x=-\log t$，用 $e^{-x/2}$ 乘函数作 $L^{2}(dt)\to L^{2}(dx)$ 酉变换。$Q+z$ 变成 $-\partial_{x}+1+i\xi$，$tc$ 变成 $e^{-3x/2}c$。于是对任意实 $w\in H^{1}_{0}(\mathbb R_{+})$，
$$
  \|E_{z}\|^{2}
     \ge\frac{16\xi^{2}\delta}{(\xi^{2}+9/4)^{2}}
          \frac{\left(\int_{0}^{\infty}w(x)e^{-3x/2}dx\right)^{2}}
                  {\int_{0}^{\infty}(|w'|^{2}+(1+\xi^{2})w^{2})dx}.
$$
先用实紧支光滑测试 $wc$ 取虚部，左侧导数移给测试后用 Cauchy，再取稠密极限。取 $a=3/2$，$b=\sqrt{1+\xi^{2}}$，最优比值为 $1/(2a(a+b)^{2})$。确实 $w=(e^{-a x}-e^{-b x})/(b^{2}-a^{2})$ 解 $(-\partial_{x}^{2}+b^{2})w=e^{-a x}$，$a=b$ 时取极限。将这个值代入 (5) 即得 (1)。

改用固定的 $w(x)=e^{-3x/2}-e^{-7x/2}$，保留整份复配对。则 $\int w e^{-3x/2}=2/15$，$\int w^{2}=8/105$，$\int|w'|^{2}=2/5$。令 $\beta$ 为 $\mathfrak b^{e}-tc$ 与 $wc$ 在换元后的配对除以 $2\delta/15$。该配对由 (5) 在任一固定频率定义，因而是在 $H^{1}_{0}$ 上的连续泛函，并由 (4) 与实结构知其为与频率无关的实数。Cauchy 及 (5) 即为 (2)。若 $\delta=0$ 则两式显然。

## 积分

记 $\ell=\log2$，并用
$$
  T_{3}=\frac43(1-\ell),\quad T_{5}=\frac45(\ell-1/2),\qquad
       m_{0}=1-6T_{5},\quad m_{1}=\tfrac32 T_{5}-\tfrac12 T_{3}.
$$
$T_{j}$ 即 $\operatorname{sech}(\pi\xi)/(\xi^{2}+j^{2}/4)$ 在全轴的积分，按[旋转稿 (6) 后](rotation.md#逐频率的平方)的同一计算。于是 $m_{0}$ 为权 $\operatorname{sech}(\pi\xi)(\xi^{2}+1/4)/(\xi^{2}+25/4)$ 的总量，$m_{1}$ 是此权除以 $\xi^{2}+9/4$ 后的积分。对 (2) 作 $d\xi/(2\pi)$ 积分，最优的常数 $\beta$ 为 $-6m_{1}/m_{0}$。由 $\widehat K\ge\widehat P_{+}$ 及 $P_{+}(0)=0$ 得
$$
    (4-6T_{3})B-\left(\tfrac83-\tfrac{16}3 T_{3}\right)\delta
        \ge \frac7{30}\left(16m_{1}-\frac{36m_{1}^{2}}{m_{0}}\right)\delta .
$$
以 $0.69314718<\log2<0.69314719$ 即得 (3)。这里同一常数不得对每个频率另作优化。

## 目标向量的积分

还可把[旋转稿 (6)](rotation.md)用在全部尾波上。令
$$
   f_{\circ}(R,\lambda)=-\mathbf1_{0<\lambda<R}
                      \frac{\lambda c}{R^{4}}\int_{0}^{R}l^{2}e^{-l}dl .
$$
这是该式中 $g_{z}$ 的逆变换。由 Plancherel 和[实轴加强 (2)](real.md)，
$$
   \|f-f_{\circ}\|_{\mathscr H}^{2}=H(0),\qquad
                      U=\int_{0}^{\infty}R(f-f_{\circ})(R)dR .
$$
确实对 $\lambda>0$ 先在 $R\ge\lambda$ 作分部积分，$\int R f_{\circ}(R,\lambda)dR=-\psi(\lambda)c$。此处在全空间也绝对收敛，因 $\|f_{\circ}(R)\|$ 在无穷端为 $O(R^{-5/2})$，零端为 $O(R^{1/2})$。该目标波不满足 (4) 的共同实分布条件，(1)–(2) 记录了这一偏差的一部分。

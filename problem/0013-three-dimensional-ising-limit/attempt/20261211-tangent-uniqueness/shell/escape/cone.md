# 所有非抛物尺度上的偏差都在二次零集中

采用[实际一步](step.md)的前提及记号。
这里 $t=\log R$，$R$ 为原格观察半径。
假设每条实际切线各有尺度律，且边际重数在 $X$ 附近恒定。
邻近参照切线 $Z$ 可随所取时刻变化，不要求为最近点。
令
$$
    y=p(t)-F(Z),\qquad r=|y|,\qquad
    V(z)=\mathcal C_X(z,z),\qquad P(z)=\langle z,V(z)\rangle/3 .
$$
观察 $t_i\to\infty$、$\mu(t_i),Z_i\to X$ 的任意序列，满足
$$
           t_i r_i\longrightarrow\infty,\qquad
           y_i/r_i\longrightarrow \xi .
$$
则有
$$
  \boxed{\qquad V(\xi)=0,\qquad H(t_i)=o(r_i^2).\qquad}               \tag{1}
$$
相应地，每个固定分离磁矩在此处的对数尺度速度是 $o(r_i^2)$。
这里不要求 C 失败，也不要求 $V$ 在法向无零点、公共核有特定维数或切线图有内部。
[多法向判据](../../../20261211-conformal-locality/choice/drift/normal/cubic.md)在无零点和图条件下已能证明 C，本节约束的是仍允许奇点的情形中**每个**足够大的偏差方向。
$1/t$ 是二次速度自身容许的衰减量级。

## 稍强的单侧结论

只假设 $t_i^3r_i^2\to\infty$，仍有
$$
                 P(\xi)\le0,\qquad
                 P(\xi)=0\ \Longrightarrow\ V(\xi)=0.              \tag{2}
$$
证明 (1) 时可同时使用时间的正、负方向，证明 (2) 时只用正向。

反设存在一个允许的时间方向 $\sigma\in\{1,-1\}$，使
$$
                  \sigma P(\xi)\ge0,\qquad V(\xi)\ne0 .
$$
在第 $i$ 次运动中**固定** $Z_i$。
在 $t_i+n\sigma\tau$ 的坐标中写 $z_n=p(t_i+n\sigma\tau)-F(Z_i)$，其中 $\tau=\log2$。
注意 $z_0=y_i$，以下压去 $i$。
令 $f$ 为 $\sigma P$ 在单位球的限制。
[实际一步 (1)](step.md)给
$$
 z_{n+1}=z_n+\sigma\kappa V(z_n)+e_n,\qquad
          |e_n|\le\delta \big(|z_n|^2+(t_i+n\sigma\tau)^{-3}\big),  \tag{3}
$$
$\kappa=2\pi\tau$。
对任意 $\delta>0$，只要时间足够晚，当前场和 $Z_i$ 都在 $X$ 一个充分小的固定邻域，就有此一致估计。
否则取递缩邻域的反例序列即可违反 (1) 型一步极限。
[速度上盖 (3)](weight.md)亦同时成立。

## 进入正值区

若 $f(\xi)>0$，已在正值区。
否则 $f(\xi)=0$，球面梯度
$$
                 \nabla_S f(\xi)=\sigma V(\xi)\ne0 .
$$
取常微分方程 $\dot b=\sigma\kappa V(b)$，$b(0)=\xi$。
方向函数 $f(b/|b|)$ 在零时的导数为 $\kappa|\nabla_S f(\xi)|^2>0$。
故在某个固定短时间 $s_*>0$ 内有 $1/2<|b|<2$，末点 $f(b/|b|)>0$。
在 $0\le n\le s_*/r_i$ 上，$z_n/r_i$ 一致逼近 $b(n r_i)$。
具体地，先停在比例范数越出 $(1/3,3)$ 或场离开速度上盖邻域的首次时刻。
在停下前，每步对任意固定分离磁矩的改变为 $O_{\mathbf f}(r_i^2)$，用[速度上盖 (1)、(3)](weight.md)以及 $\log H$ 的 Lipschitz 界。
总改变 $O_{\mathbf f}(r_i)$，故全部这些场及停止处的场一致趋于 $X$。
时间在负向时仍大于 $t_i/2$，由 $t_i r_i\to\infty$，正向不须这个条件。
(3) 中实际的 $\delta$ 因而可取 $o(1)$，且 $t_i^{-3}=o(r_i^2)$。
除 $r_i$ 后成为步长 $r_i$ 的 Euler 递推，每步误差 $o(r_i)$。
在所列紧环带上向量场 Lipschitz，逐步求和或用离散 Grönwall 即得所需逼近，停止条件不能先发生。

因此可以从 $|z_n|\asymp r_i$、$f(z_n/|z_n|)$ 有固定正下界的时刻重新起步。
此时的场仍趋于 $X$。

## 角向边界与走出时间

取低于上述下界的正则值 $\beta>0$。
存在性只用光滑函数的 Sard 定理，球面零维时在两个函数值之外取 $\beta$。
若该值无原像，下文跨越边界的情形自动消失。
否则在 $|f-\beta|\le\eta$ 的薄层有 $|\nabla_S f|\ge c_1>0$。
以 $s=|z_n|$、$u=z_n/s$ 计，只要 $s$ 不小于重新起步时的长度且时刻仍不早于 $t_i/2$，则 (3) 的时间底项为 $o(s^2)$。
Taylor 展开给
$$
 \begin{aligned}
     |z_{n+1}|-s&= 3\kappa f(u)s^2+O((\delta+s)s^2),\\
     f(z_{n+1}/|z_{n+1}|)-f(u)
                 &=\kappa s |\nabla_S f(u)|^2+O((\delta+s)s).
 \end{aligned}                                                       \tag{4}
$$
第二行将速度投到单位球切空间，径向分量不参与。
先固定足够小的 $\delta$，再把半径上限取为足够小的固定 $\epsilon$。
从 $f\ge\beta$ 出发，薄层中第二行严格为正，薄层外一步不能越过整个薄层。
故在这个域内始终 $f\ge\beta$，且
$$
                    c s^2\le |z_{n+1}|-s\le C s^2 .
$$
每步 $1/s$ 至少减少固定正数。
因此 $O(1/r_i)$ 步内必达到半径 $\epsilon$，或更早离开所用场律邻域。
负向所需的步数仍为 $o(t_i)$，故时间条件充足。

## 先取固定出口的极限

只走到一个随 $i$ 趋零的半径，尚不足以把位移视为两条实际切线的割线。
下面先选与 $i$ 无关的半径再取切线。
由[速度上盖](weight.md)及 (4)，直至首次离开，任意固定磁矩从重新起步处的总变化至多
$$
                     C_{\mathbf f}\sum_n |z_n|^2
                                  \le C'_{\mathbf f}\epsilon .
$$
先固定 $\epsilon$，从相同起点走到半径 $\epsilon$。
当 $\epsilon$ 足够小时，场仍不能先离开既定邻域。
否则取 $\epsilon\downarrow0$ 的反例，在每个反例中取充分大的 $i$，使重新起步长度远小于 $\epsilon$，起步场趋于 $X$。
同一总变化上盖给首次离开处也趋于 $X$，矛盾。
现在对每个固定的充分小 $\epsilon$，送 $i\to\infty$ 取终点极限 $Y_\epsilon$。
这是实际切线，且
$$
 \begin{aligned}
    \epsilon\le |F(Y_\epsilon)-F(X)| &\le \epsilon+C\epsilon^2,\\
    f\left(\frac{F(Y_\epsilon)-F(X)}
                 {|F(Y_\epsilon)-F(X)|}\right)&\ge\beta .
 \end{aligned}
$$
当 $\epsilon\downarrow0$ 时，全部固定分离磁矩的同一变化上盖给 $Y_\epsilon\to X$。
由[非零割线](../../../20261211-conformal-locality/choice/drift/secant/curve.md)和[三点共振](../../../20261211-conformal-locality/choice/spectrum/resonance.md)，这些单位割线的任意极限属于 $C_X$ 的公共核。
实际上只用[二次公式的固定点情形](../../../20261211-conformal-locality/choice/beta/step.md)给出的 $V=0$ 就足够。
这与 $f\ge\beta>0$ 矛盾，得到 (2) 以及两侧时间均可用时的 $V(\xi)=0$。
再用[实际一步 (2)](step.md)即为 (1)。

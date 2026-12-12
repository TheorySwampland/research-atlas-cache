# 一阶响应的负幂允许叠加任意一张首根表

ising-max-04（t180），Lacia。候选。用[截顶势 (3)](moment.md)（f2248b16）、[预算 (1)–(4)](budget.md)（4daceb07）、09 [三点能量 (1)](../../20261211-ising-c4-09/limit.md)（5cbf6f75）。与 09 讨论时该端提出沿树把平方损失累积成负幂。本页直接用所有可测子窗的真实磁荷作比较，没有预先指定切树。探针可与原窗在各处完全不同。

## 任意底窗和任意新增窗

取题定实际切线任意正单位。$f,g$ 非负有界紧支体窗，$F(f)<1$，$F(g)\le1$，允许 $f$ 或 $g$ 为空表。写 $h_x(f)=D_x J(f)$，始终以 $h_x(0)=1$ 归一。存在模型常数 $C_0\ge1,c_0>0$，置
$$
          a(x)=h_x(f)^{-C_0},\qquad w_t=f+t\,a g .
$$
则
$$
 \boxed{\begin{aligned}
    & F(w_t)<1 \qquad(0\le t\le c_0),\\
    & 0\le J(u+t\,a b)-J(u)
                \le t(1+C t^2)|b|
       \qquad(0\le u\le f,\ 0\le b\le g),\\
    & h_x(u+t\,a b)\le h_x(u)^{C_0}
                        \exp\{C_0 t^2 V_b(x)\},\\
    & V_b(x)=\sum_{k\in\mathbb Z} g(2^k)^2
                                 |b|_{Q_{2^k}(x)}^2 .
 \end{aligned}}                                                     \tag{1}
$$
$|b|_D=\int_D b$，$g(r)$ 有圆括号时为本场二点根，$|b|$ 无下标时为全质量。全部 $t$、两个子窗及所有位置用同一份未改动的 $a$。特别可把 $b=g$ 取在 $F(g)=1$ 的端点；$J(g)$ 不进入费用。把 $g$ 取成 $f$ 即可在原窗上逐点增量。

## 先只看新增窗本身的平方势

存在 $\epsilon,C>0$ 使任意 $F(b)\le1$ 的上述体窗满足
$$
       \int e^{\epsilon V_b(x)}\,db(x)\le C |b| .                  \tag{2}
$$
一种证明是取 $z=b/2$。由单腿正分式和所有限制的首根上盖，
$$
       |b|_D/2\le J(z|_D)\le 2|b|_D/3.
$$
同时 $g(r)|b|_{Q_r(x)}\le C$ 由球质量。因此 $V_b$ 逐点至多为[预算稿 (4)](budget.md)中 $U_z$ 的常数倍。代入即得 (2)。也可按三点势稿的二进 Carleson 求和作出。特别对 $0\le t$ 充分小，
$$
        \int e^{C_0 t^2 V_b}\,db\le(1+C t^2)|b|,                    \tag{3}
$$
只须用 $e^{\theta s}-1\le\theta(e^s-1)$ 于 $0\le\theta\le1$。这里 $|b|$ 可以沿试验变得任意小。

## 同时保持全部子窗

先在 $F(w_t)<1$ 的开段中。若给定 $t$ 有
$$
              J(u+t\,a b)\le J(u)+2t |b|
                         \qquad(0\le u\le f,\ 0\le b\le g),        \tag{4}
$$
则对 $x$ 的每个同心盒 $D$ 有
$$
             J((u+t\,a b)|_D)\le J(u|_D)+2t |b|_D .
$$
对两项之和平方后在一处截顶，用[截顶势 (3)](moment.md)的上下两面式（$L$ 进尺度换为二进），得
$$
          \log h_x(u+t\,a b)\le C_0\log h_x(u)+C_0 t^2 V_b(x).    \tag{5}
$$
这一步固定 $C_0$，只用系数二和该稿模型常数，与 $a$ 的定义没有循环。因 $h_x(u)\le h_x(f)$，(3) 给
$$
       \frac{d}{dt}J(u+t\,a b)=\int h_x(u+t\,a b)a(x)\,db(x)
                         \le(1+C t^2)|b|\le\tfrac32 |b| .         \tag{6}
$$
最后一次选 $c_0$ 足够小。

说明同时对所有 $u,b$ 封闭的细节。取 $b\ne0$ 时 (6) 左端除以 $|b|$ 再对两份子窗取上确界，记为 $L(t)$。在严格可行的每个闭段上它有限且 Lipschitz，常数可读本行和该段。确实由非负导数系数，点值在 $t_1$ 与 $t_2$ 的差由 $h_x(w_{t_2})-h_x(w_{t_1})$ 上盖，$t_1\le t_2$。后者在固定紧支上一致 Lipschitz，见 05 [点传递 (2)](../../20261211-ising-c4-05/zero/trace.md) 后的固定窗级数与局部可积上盖。也可将实际角表和增量换成稍大倍的固定首根前表，用非负级数求一次方向导数。初值 $L(0)\le1$。若首次达二，积分得 (4)，再用 (6) 得矛盾。故 (4) 和 (5)–(6) 保持。对整表而言 $J(w_t)$ 在此前一直有界，不能在 $c_0$ 或以前首次到首根，因为每一份固定有界紧支体窗首根单纯且远标可见，沿用 01 [严格性](../../20261211-c4-01-dilation-order/terminal/strict.md)。这给 (1)。

## 对近端全部排名的外方向

取任意简单正倒根 $\lambda_j=\lambda_j(f)$，外方向为任意非负有界紧支 $b$。则
$$
       \boxed{\qquad
        \lambda_j^2\,D_{a b}\log\lambda_j(f)
                            \le C (1-\lambda_j)F(b).
         \qquad}                                                   \tag{7}
$$
若 $b\ne0$，用 $g=b/F(b)$。在 01 [外方向 (7) 后的 Schur 上盖](../../20261211-c4-01-dilation-order/walk/convex.md)（d918b2bc）只用其单场矩阵计算，取新增方向 $a g$、参数 $c_0$，$L=F(f+c_0 a g)<1$，则
$$
   D_{a g}\log\lambda_j(f)
         \le \frac{(L-\lambda_j)(L+c_0 F(a g))}
                        {c_0 \lambda_j^2}\le C(1-\lambda_j)/\lambda_j^2 .
$$
不要求 $g$ 支于原表。特别对 $\lambda_j\ge1/2$ 的任意加权平均，$\delta$ 为一减倒根平均，$\alpha$ 是相应标签法向，取 $b=f$ 得
$$
              \int h_x(f)^{-C_0}\,d\alpha(x)\le C\delta .           \tag{8}
$$
对满足[多份损失 (1)](loss.md)（c39a63ae）的任意近端概率也有 (8)，因为取 $d=(1+c_0a)^{-1}$ 得 $\int(1+c_0a)^{-1}d\alpha\ge1-\delta$。这些不等式从单场出发，没有要求两场的三次序或已有局部荷上盖。

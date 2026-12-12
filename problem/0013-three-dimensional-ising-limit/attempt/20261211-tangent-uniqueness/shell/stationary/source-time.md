# 固定动量中心时的时间导数

沿用[磁源热流的高斯权 (1)–(2)](source-cone.md)和 10 [压缩位置热流 (1)–(5)][heat]及其候选输入。$X$ 固定为任一实际切线，沿一根水平轴用 $P$。在梯度闭像上取 $T$ 为压缩位置平方，$\zeta=(1+T)DU_1$ 为无穷远磁源，$F_z=e^{-zT}\zeta$，$\Re z>0$。以下不用首态。令
$$
 \begin{aligned}
   W_X(t,b)&=e^{bP-b^2 t}F_t,\qquad
    M_X(t,b)=\|W_X(t,b)\|^2,\qquad b\ge0,\\
   h_X(t)&=\|F_{t/2}\|^2,\qquad
    \Phi_X(t,c)=W_X(t,c/t)\qquad(c\ge0).
 \end{aligned}
$$
$M_X$ 是 10 热流稿的普通平方范数，不含额外高斯权。$\Phi_X$ 的动量中心始终为 $2c e_1$。

## 结论

记 $\alpha,\beta$ 为磁滑动幂，$1/2<\alpha\le\beta<3/4$，$\theta=2\beta-1<1/2$。有
$$
 \begin{aligned}
      & h_X(t)\asymp [\sqrt t K_X(1/\sqrt t)]^{-1},\\
      &M_X(t,b)+t^{-1}\|\partial_b W_X(t,b)\|^2
                         \le C h_X(2t)(1+b\sqrt t)^\theta,\\
      &\boxed{\quad
       \| (t\partial_t)^j \Phi_X(t,c)\|^2
          \le C_j h_X(2t)(1+c/\sqrt t)^\theta
                               \log^{2j}(2+c/\sqrt t) .
             \quad}
 \end{aligned}                                                       \tag{1}
$$
$j$ 为任意固定非负整数。关键是最后一行的导数按**固定 $c$**计算。若在 $W_X$ 中固定 $b$，位置中心的导数会额外付出 $b$。这份对数上盖足以在[两时刻的比较](source-diagonal.md)中消去中心对齐后的差。

## 实轴与换元

$h$ 的上盖见[热流 (1)][heat]。在该稿的 $G(1/\sqrt t)=\int_0^\infty u e^{-u/t}h(u)\,du$ 中，小于 $\epsilon t$ 的部分至多
$$
       C\epsilon^{3/2-\beta}\,t^{3/2}/K_X(1/\sqrt t).
$$
另段由 $h(\epsilon t)t^2$ 上盖。用 $G$ 的下盖，固定 $\epsilon$ 充分小，再按固定倍数比较 $K$，即得首行。由 Laplace 表示还可知 $|(t\partial_t)^j h(t)|\le C_j h(t/2)\le C_j' h(t)$。

按单位 $r=1/\sqrt t$，$Y=X_{[r]}$，$F_{s t}$ 对应新切线的 $F_s$ 乘 $\sqrt r/g_X(r)$，来自[共同算子图 (2) 后](source-graph.md#作差后反演)的 $q$ 换元和物理梯度。$P$ 对应 $P_Y/r$。于是 $W_X(s t,b)$ 在此单位对应 $W_Y(s,b/r)$ 乘同一范数因子，$\Phi_X(s t,c)$ 对应 $\Phi_Y(s,c r)$。先取 $1/2\le s\le2$，对 $b\ge2$ 由[光向误差 (1)](source-cone.md)
$$
      \|e^{|\mathbf P-2sb e_1|^2/(8s)}W_Y(s,b)\|^2
             \le C/(b K_Y(b))\le C b^\theta.
$$
小 $b$ 用同稿引用的共同图。导数 $\partial_b$ 只乘 $P-2sb$，由该高斯权吸收。得 (1) 次行及末行的 $j=0$。

## 复时间的精确高斯系数

现只用单位时间附近。令 $|z-1|<1/2$，$x=\Re z$，$\gamma=1/4+\beta/2$。有
$$
     \boxed{\qquad
       \Phi_X(z,c)=e^{(c/z)P-c^2/z} F_z,\qquad
              \|\Phi_X(z,c)\|\le C (1+c^2)^\gamma .
          \qquad}                                                    \tag{2}
$$
右侧向量为全纯延拓，实轴时已知。这里还没有使用 (1) 次行。必须保留 $c^2/z$ 的确切系数，不能把 $e^{(c/z)P}$ 单独上盖为多一固定倍的指数。

先记 $H_s=F_{sz}$，$0<s\le1$。由谱定理 $\|H_s\|\le C s^{-\gamma}$。取 $l=(1+c^2)^{-1/2}$，径向截断 $j$ 在 $p=|\mathbf p|\le l$ 为零，$p\ge2l$ 为一。按 10 [热流 (2)–(3)][heat]的零动量源证明，
$$
   \|j H_s\|\le C l^{-1}s^{1/2-\gamma},\qquad
   \|\chi H_s\|\le C l^{-2}s^{1-\gamma}
                  \qquad(0<s\le l^2),                             \tag{3}
$$
其中 $\chi$ 为再向外一档的截断。确实 $j\zeta=0$ 于 $T$ 的图对偶，故
$$
      j H_s=z\int_0^s e^{-(s-v)zT}[T,j] H_v\,dv .
$$
交换子的一次微分移到左槽，需付 $C[l^{-1}(s-v)^{-1/2}+l^{-2}]$。这里用的是 $x>1/2$，不用实时间的点态热核。第二份交换子的导数支在 $j=1$ 内，右槽可直接代入首个上盖，于是得 (3)。

取 $d=\Re(c/z)=c x/|z|^2$，在动量空间取 $\varphi=\min(d p_1,n)$，$n\ge1$。对任意有界实 Lipschitz 乘子 $m$，
$$
 \frac12\partial_s\|m H_s\|^2
                      =-\Re[z\,\mathfrak t(m^2H_s,H_s)],
$$
其中$\mathfrak t$ 为 $T$ 的型，等于标记动量框架中的梯度内积。展开并对 $\nabla(m H_s)$ 配方得
$$
       \tfrac12\partial_s\|m H_s\|^2
              \le (|z|^2/x) \|\,|\nabla m| H_s\|^2 .
                                                                    \tag{4}
$$
实交叉项在展开中消去，虚交叉项只付 $(\Im z)^2/x$，加上 $x$ 正好给所写常数。乘子和弱导数按动量表示计算。

先取 $m=\chi e^\varphi$。导数打在 $\chi$ 上时指数有统一上盖，其余部分由 $d m$ 上盖，故 (4) 右侧至多 $C l^{-2}[\|m H_s\|^2+\|j H_s\|^2]$。由 (3)，固定 $n$ 后 $\|m H_s\|$ 的初值为零。积分至 $s=l^2$ 得 $\|m H_{l^2}\|^2\le C l^{-4\gamma}$。加回紧支部分，得到 $\|e^\varphi H_{l^2}\|\le C l^{-2\gamma}$。再取 $m=e^\varphi$，此时 (4) 的系数是准确的
$$
             (|z|^2/x)d^2=\Re(c^2/z).
$$
积分到一，送 $n\to\infty$，得 (2)。先在有界水平谱段上检验全纯性，由共同局部上盖和稠密性得向量全纯。

## 对数代价

在直径 $[3/4,5/4]$ 的上下半圆盘内用 (2)，直径上用 (1) 次行。对任意二次单位测试应用两常数定理。在圆心附近，外圆弧的调和测度至多 $C|\Im z|$，可由其关于直径的奇延拓及内点梯度上盖看出。于是
$$
      \|\Phi_X(z,c)\|\le C(1+c)^{\theta/2}
                           \qquad(|z-1|\le c_0/\log(2+c))
$$
取 $c_0$ 固定充分小。Cauchy 公式给单位时间处的导数。按前述换元，固定缩放因子再求导，即为 (1) 末行。这里的导数上盖不要求先证磁源幅度取等。

[heat]: ../../../20261211-ising-c4-10-replica-coupling/orbit/heat.md

# 任意切向速度的面上接触差

沿用 [伸缩接触差](exchange.md) 全部记号和候选输入。另用 t13t [法向仿射通量的刚体旋转公式](../../20261211-conformal-locality/choice/comparison/flux.md) 与 ising-c4-05 [伸缩通量 (2)–(5)](../../20261211-ising-c4-05/energy/trace.md)。该稿首式已给梯度速度，本页也允许旋度非零的速度。

## 公式

令 $v$ 为任意实光滑紧支二维向量场。将 $\mathfrak D$ 中的 $|x-y|^2$ 换成
$$
             w_v(x,y)=(v(x)-v(y))\cdot(x-y)
$$
定义 $\mathfrak D_v$。若 $F$ 有界、紧支于正高度，则
$$
 \boxed{\qquad
 \begin{aligned}
 \mathfrak D_v(u_F)
      &=\iint w_v(x,y) Q_F(y,x)\,d^2x\,d^2y\\
      &=-2\sum_{a=1}^2\int v_a(x)
                      \langle T_{3a}(x,0)F\rangle\,d^2x
       =- E\sum_a\mathcal R_a(v_a)u_F .
 \end{aligned}\qquad}                                              \tag{1}
$$
$Q_F$ 是 ising-c4-05 [镜奇消去稿](../../20261211-ising-c4-05/energy/cancellation.md) 的核。$P$ 为 [伸缩稿 (1)](exchange.md) 中的任意分离面磁窗积。记 $P[i:a]$ 表示把第 $i$ 枚窗 $\phi_i$ 换成 $a\phi_i$。则
$$
 \boxed{\quad
     \mathfrak D_v(P)-\mathfrak D_v(u_{P_h})
          =\frac{q_X(h)}{2}\sum_i E P[i:\operatorname{div}v]
                             +O_{\boldsymbol\phi,v}(h^\delta).
       \quad}                                                      \tag{2}
$$
特别地，任意散度为零的移动都没有主导接触差，即使其局部剪切非零，亦即此差只读水平对称梯度的迹。这里的 $q_X$ 正是 [同一径向积分](exchange.md)。未证明 $q_X$ 定号。

## 用一次法向权旋转

定义 $U(q,t)=\int q(x) E[T_{33}(x,t)\mid\xi]\,d^2x$，
$$
             I_t(q,g)=\langle U(q,t),L_g u_F\rangle,\qquad
             L_g=-\mathcal R_3(g) .
$$
将 $q(x)g(y)$ 上的配对按 ising-c4-05 [伸缩通量 (5)](../../20261211-ising-c4-05/energy/trace.md) 延拓到光滑两点权。$w_v(x,y)$ 在对角有二次零点且绝对值至多 $\|\nabla v\|_\infty |x-y|^2$，因此
$$
             \mathfrak D_v(u_F)=-\lim_{t\downarrow0} I_t(w_v).
$$
这里与分离权的识别和整体 $Q_F$ 可积性同 [伸缩稿](exchange.md)。说明非紧支两个尾部。$w_v$ 只有一端可在半径 $R\gg1$ 的远环。若 $y$ 远，$x$ 权在固定紧集，$y$ 端至多一次增长，按所引稿的 $y$ 远估算额外多付 $R$，每档为 $O(R^{-p})$，$p>1$。若 $x$ 远，远端权只一次增长，正是该稿 $z$ 远估计。两个尾和均一致于小 $t$。

将 $w_v$ 展开，按上述同一份截断取限。对紧支 $g$，以 $q=1,x_a$ 定义的 $I_t(q,g)$ 都为零，见同一稿“减去仿射项”。于是
$$
      \mathfrak D_v(u_F)
        =\lim_{t\downarrow0}\left\{-I_t(x\cdot v,1)
                               +\sum_a I_t(v_a,x_a)\right\}.        \tag{3}
$$
第二变量的常权和一次权由通量稿的远环上盖收敛到相应算子。

写 $M_{ij}(x,b)=\langle T_{ij}(x,b) F\rangle$，此处 $M$ 只用于本节，$b$ 为高度。固定小正 $t$，反射及 $L_1=A$ 给
$$
               I_t(q,1)=\int q(x)\partial_b M_{33}(x,-t)\,d^2x .
$$
对 $L_{x_a}$，使用速度 $V_3=x_a,V_a=-b$ 的刚体旋转，$L_{x_a}$ 取其负导数。若只转动 $F$，同时把旋转移回插入点及指标，其导数为
$$
       2 M_{3a}(x,b)-x_a\partial_b M_{33}(x,b)
                                      +b\partial_a M_{33}(x,b).
$$
确实旋转矩阵第三行在第 $a$ 列的一阶增量为一，张量的两个指标各给一次 $M_{3a}$。插入位置使用逆旋转。故
$$
 I_t(q,x_a)=\int q(x)\big[
           x_a\partial_b M_{33}(x,-t)-2 M_{3a}(x,-t)
                                   +t\partial_a M_{33}(x,-t)\big]\,d^2x.
$$
可先对正高度光滑柱函数用旋转公式，再作固定正高度支撑下的同上界二次逼近。各仿射通量按固定高度的壳代表及 [通量 (1)–(5)](../../20261211-conformal-locality/choice/comparison/flux.md) 的近面、远环一致费用传递。代入 (3)，两份法向导数相消。$q$ 支撑紧，分离位置导数有界，送 $t\downarrow0$ 得 (1)。

## 单腿附近的线性速度

取固定分离点组 $x_i$，在与 [伸缩稿 (7)](exchange.md) 相同的水平截断下，将 $v(y)$ 写作
$$
     v(x_i)+(\nabla v)(x_i)(y-x_i)+O_v(|y-x_i|^2).
$$
常数项给 $\sum_i v(x_i)\cdot\nabla_i S_n$，截断外和半环误差仍为 $O(h r^{-2-\beta})$。对余项，由该稿 (5) 得点配对上界 $C (|y-x_i|^2+h^2)^{-3/2}$，乘距离平方并积分只花 $O(r)$。一次项在同一局部展开后，因水平角积分
$$
         \int_{S^1} \omega_a\omega_b\,d\omega=\pi\delta_{ab}
$$
（这里用通常弧长），只留下 $\operatorname{div}v(x_i)/2$ 乘径向标定 $q_X(h)$。于是
$$
 -\mathfrak D_v(u_{P_h})
  =\int\left[\sum_i v(x_i)\cdot\nabla_i S_n
       +\frac{q_X(h)}2\sum_i\operatorname{div}v(x_i)S_n\right]
                      \prod_j\phi_j(x_j)\,d\mathbf x+O(h^\delta).
$$
第一项由 [面上密度 (5) 后](score.md) 是 $-\mathfrak D_v(P)$，得 (2)。

这也给一个检验。若想在真面读数和预测变量之间传递去掉对角的二次权，令 $v$ 在每个测试窗邻域各自为一枚仿射函数即可独立读取每一条磁腿的接触项。即使固定面上的剪切已经能传递，仍要单独处理散度方向。

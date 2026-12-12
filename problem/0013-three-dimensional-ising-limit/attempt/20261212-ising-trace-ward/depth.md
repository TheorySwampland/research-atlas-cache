# 同一个定向读数在深处为何已有有界端点

Lacia，`ising-trace`。沿用[二边割 (1)–(7)](cycle.md)、[三值流 (1)–(3)](flow.md)的临界无限自由态。这里对比同一张代表图的两个深度。远离镜面的读数有真正的端点公式。深处与贴镜的归一化不同，不能直接用前者替换后者。

## 两种深度

水平位移 $y\in\mathbb Z^2$，$K(y)=E\sigma_{0,0}\sigma_{y,0}$。对整数 $h\ge1$ 置
$$
 \begin{aligned}
     F_i^h(x)&=\sigma_{x,0}\sigma_{x+e_i,h}
                                 -\sigma_{x+e_i,0}\sigma_{x,h},\\
     G_h(y)&=\sum_{i=1}^2 E F_i^h(0)F_i^h(y),\qquad
     J_h(y)=-c_t G_h(y)\quad(|y|\ge2).
 \end{aligned}
$$
$h$ 为奇数时，$J_h$ 恰是同一份[模四流](flow.md)在距贴镜格层 $(h-1)/2$ 处两方向的协方差之和。$h=\infty$ 指两层取自独立同律样本。由分离混合，固定 $y$ 时确是深度极限。在 $h=1$ 有[二边割 (7)](cycle.md)
$$
           \sum_{M\le |y|<N}|y|^4J_1(y)
              =\frac{2\pi c_t l_F^2}{3}\mathcal S(M,N)+O(1).         \tag{1}
$$

在 $h=\infty$ 则有**不需要 C 的**公式。令 $\Delta_i$ 为单位二阶中心差，$\Delta_\parallel=\Delta_1+\Delta_2$。对所有大 $N>M$，
$$
 \boxed{\begin{aligned}
       \frac{J_\infty(y)}{K(y)^2}
          &= 2c_t\sum_{i=1}^2
                       \left(e^{\Delta_i\log K(y)}-1\right),\\
       \sum_{M\le |y|<N}\frac{J_\infty(y)}{K(y)^2}
          &=2c_t\left[\mathcal B(N)-\mathcal B(M)\right]+O(M^{-2}),\\
      \mathcal B(R)&=\sum_{\substack{|y|<R\le |z|\\ |z-y|=1}}
                                   \log\frac{K(z)}{K(y)},\qquad
                    |\mathcal B(R)|\le C .
 \end{aligned}}                                                     \tag{2}
$$
确实单方向磁矩是 $2[K(y)^2-K(y+e_i)K(y-e_i)]$。由[固定磁点差分 (5)](pin.md)及[滑动幂 (2)][base]，在距离 $r$ 处一、二阶格差至多 $C g_r^2 r^{-1},C g_r^2 r^{-2}$，$K\asymp g_r^2$。故对数二阶差为 $O(r^{-2})$，指数的一次展开余项可绝对求和。一次项就是离散散度，内边逐对相消。边界上 $O(R)$ 条边各付 $O(1/R)$。若用固定深度极限得到的独立样本，只在 $y$ 取大以后才作 (2)，不需要连同 $y$ 交换极限。

也可在**同一图**上作 (2)。令 $h_y$ 为任意奇数，满足 $h_y\ge |y|^L$，$L$ 为足够大的固定数。则将 $J_\infty(y)$ 换成 $J_{h_y}(y)$ 只多 $O(M^{-\epsilon})$。由 GKS 和 Lebowitz，四点分成上下两对时，误差由跨层二点积的两种配对上盖，即 $C g_{h_y}^4$。归一以后至多 $C(|y|/h_y)^{4\alpha}$，选 $4\alpha(L-1)>2$ 即可。这里深度随读数改变，所有边的联合律仍由同一模四流给出。

## 两个实数平方的精确差

取原格层转移 $P$，水平平移为 $U_i$，方向使 $U_i\sigma_x=\sigma_{x+e_i}$。用零层 $L^2$，$P$ 是自伴正压缩，由最近邻 DLR 与键镜反射正性；层间联合期望为 $\langle f,P^h g\rangle$。记
$$
 \begin{aligned}
     v_y&=P^{h/2}(\sigma_{0,0}\sigma_{y,0}),&
     H_h(y)&=\|v_y\|^2,\\
     R_i^h(y)&=\|v_{y+e_i}-U_i v_{y-e_i}\|^2,&
     P_i^h(y)&=\|v_y-U_i v_y\|^2 .
 \end{aligned}
$$
$H_h$ 是两根高度 $h$ 的竖磁对的普通联合期望，未作中心化。第一份平方移动两端改变间距而保持中心，第二份作同向平移。此处 $P_i^h$ 只是一份实数，非算子。则
$$
 \boxed{\quad
      G_h(y)=\sum_{i=1}^2[R_i^h(y)-P_i^h(y)]
                                      -\Delta_\parallel H_h(y).
 \quad}                                                             \tag{3}
$$
将四项展开，格面配对为
$2\langle v_y,U_i v_y\rangle-2\langle v_{y+e_i},U_i v_{y-e_i}\rangle$，极化即得。$h=\infty$ 时 $v_y=K(y)\mathbf1$，所以 (3) 精确返回 (2)。

还可分离出两端真空分量之外的**全部**修正。取
$$
       w_y=P^{h/2}(\sigma_{0,0}\sigma_{y,0}-K(y)),\qquad
       W_h(y)=\|w_y\|^2 ,
$$
将两份平方用 $w$ 重算记作 $\widetilde R_i^h,\widetilde P_i^h$。则
$$
     \frac{J_h(y)-J_\infty(y)}{c_t}
          =\Delta_\parallel W_h(y)
                  +\sum_i[\widetilde P_i^h(y)-\widetilde R_i^h(y)] .
                                                                    \tag{4}
$$
这一步没有比较两种移动的大小。特别在 $h=1$，$H_1(y)-K(e_3)^2$ 为热二点，这里 $K(e_3)$ 指原格竖向最近邻磁矩。对此项取两个差的量级一般比六次主项大，详见[偏差 (5)–(6)](bias.md)。不得在 (4) 给每项分别加 $|y|^4$ 后无条件求和。

## 对所缺比较的精度

(1)–(2) 的两种求和项都至少有 $O(|y|^{-2})$ 的上盖。任取固定实数 $a$，若存在一列 $N\to\infty$ 及某个固定充分大 $M$ 使
$$
       \sum_{M\le |y|<N}
           \left[|y|^4J_1(y)-a\,\frac{J_{h_y}(y)}{K(y)^2}\right]\le C ,
                                                                    \tag{5}
$$
即给全体切线无迹。这里 $h_y=\infty$ 或上面的充分大奇深度。深处对比项已有双向有界部分和，故 (5) 并未在逻辑上减弱[二边割 (7)](cycle.md)的条件。新的信息是相同的两个方向在深处具有精确的磁对数散度，并有 (3)–(4) 刻画离开这一极限时两份分开的平方。未得 (5)。

[base]: ../20261211-tangent-uniqueness/rigidity/upper.md

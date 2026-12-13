# 每个内角的严格正曲率

在[二阶公式 (1)](cusp-slope.md)上另加同一磁切线的 E，用于[线外解析性](shell-analytic.md)。则
$$
          \boxed{\qquad
                   b_X''(\theta)>0\qquad(-\pi<\theta<\pi).
                 \qquad}                                                     \tag{1}
$$
特别在每个固定内紧区间有严格正的统一下界。这里是关于**折角**的二阶导数，没有把幂双侧界本身用作严格凸性。

## 在对侧检出一阶响应

按[折角稿](cusp.md)用两臂方向 $e_a=(0,\sin a,\cos a)$ 和 $f_b=(0,\sin b,-\cos b)$，$a,b\in(-\pi/2,\pi/2)$。写 $H(a,b;x)$ 为这两条无限射线的热亏损。固定 $a=b$。声称仅使 $b$ 变化，$\partial_b H$ 在 $z>0$ 的某个线外点非零。

若否，[线外解析性](shell-analytic.md)给 $\partial_b H=0$ 于两射线的整个补集。考虑沿 $x$ 坐标轴的转动，取符号使 $(a,b)$ 变为 $(a-u,b+u)$，相应正交矩阵记 $R_u$。在每个固定线外点有
$$
            \left.\frac{d}{du}\right|_0 H(a,b;R_{-u}x)
                                =-\partial_a H+\partial_b H .
$$
左侧是同时转动两条臂的结果。右侧的链式法则可由[单臂 (1)](ray-motion.md)依次改变两份参数。对任一固定小球中的热插入，给壳后函数有界，故对两参数分别连续且局部 Lipschitz，一阶差商的误差也局部一致，偏导因而联合连续。

在 $f_b$ 附近取一固定小球远离第一臂。在此球内 $x$ 到第二臂的距离记 $r$。有
$$
                        |\partial_a H(a,b;x)|\le C r^{-e}.                 \tag{2}
$$
因为第一臂转动时可在整个小球上用[单臂 (1)](ray-motion.md)的一致密度导数，另在 $x$ 周围的半径 $r/4$ 无线球上用[壳投影 (2)](line-shell.md)，其范数至多 $C r^{-e}$。同时有
$$
                      H(a,b;x)= h_* r^{-e}(1+o(1)),\qquad h_*>0 .          \tag{3}
$$
确实将第二臂换成完整直线，两图在固定球内相同。小壳上的偶边际有 $O(r^{2\alpha})$ 的相对误差，见[有号偶比较 (2)](signed-even.md)。乘热插入上盖后，(3) 来自[直线热亏损 (6)](line-energy.md)。在沿此臂纵向坐标近一处上述估计一致。

取单位圆上靠近 $f_b$ 的点至该射线的角距由 $\gamma$ 变到 $2\gamma$，全部在原平面内。按反设及 (2)，沿这段圆弧 $H$ 的变化至多 $C\gamma^{1-e}$，但 (3) 给绝对变化渐近于 $h_*(1-2^{-e})\gamma^{-e}$，矛盾。这证明声称。

由[共同壳 (2)](line-shell.md)，该热插入可用一份支在 $z>0$ 的固定有界壳函数读取。用连续磁柱测试逼近，由单臂边际的有界密度导数可保留非零差。因此存在远离原点及两臂的紧支磁读数 $|F|\le1$，支在正半空间，选择符号后对 $\delta>0$ 充分小有
$$
               E_{a,a+\delta}F-E_{a,a}F\ \ge\ c\delta .                    \tag{4}
$$

## 每一档的误差可以同时累计

取[四图中两臂](cusp.md)的有限截断 $[1,H]$，考虑 $a$ 与 $a+\delta$ 两种角。每一格图先于对称大自由盒内作。镜面 $z=0$ 取过站层，两侧半图的条件权相乘。与[相对熵 (1)](corner-entropy.md)完全相同，面边际记 $\pi$，有
$$
   \begin{aligned}
     \log \frac{Z_{a,a} Z_{a+\delta,a+\delta}}{Z_{a,a+\delta}^2}
        &=D_{\rm KL}(\pi_{a,a+\delta}\Vert\pi_{a,a})\\
        &\quad +D_{\rm KL}(\pi_{a,a+\delta}\Vert\pi_{a+\delta,a+\delta}).
   \end{aligned}                                                             \tag{5}
$$
第一份恰为整个闭正半图两律的相对熵，二者的给面内核相同。以下只用这个下盖。

以固定大 $K$ 在半径 $l=K^j$ 上取 (4) 的伸缩读数 $F_j$，含 D 所需的磁单位换算，仍在 $[-1,1]$ 内。只留 $C_\delta\le l\le H/C_\delta$。原来两条无限射线在每一档均有相同差。截短两端所引误差在读数处至多 $C[(1/l)^{2\alpha}+(l/H)^{2\alpha}]$，由[有号偶比较](signed-even.md)，中心改动在一小盒，远端用相同大盒内的规格。取 $C_\delta$ 足够大。对于固定 $\delta,H$，先令宿主足够大，再令格距充分小，所选有限 $m$ 档的各期望差均至少 $c\delta/2$。$K$ 可始终不依赖 $\delta$。

需要在熵下界保留 $\delta^2$，因此不能把疏取的公比再加大到随 $\delta$ 发散。记 $S=\sum_j F_j$，在 $(a,a)$ 参考格律中有
$$
                  \log E \exp\{\lambda(S-ES)\}\le C m\lambda^2
                                  \quad(\lambda\in\mathbb R).              \tag{6}
$$
从小到大给出各档上完整的读数支撑自旋，取 Doob 鞅。给定前面任意记录，对当前档两种记录，未来第 $k$ 档均值之差至多 $C K^{-\alpha(k-j)}$，按[实场赔率 (1)](signed-film.md)把已给站视作共同背景，当前整档作为小端，未来档在相应大球外。$K$ 只须使第一档比较小于固定常数，因为支集在固定比例环内。故每步差的绝对值至多同一常数，逐步用有界变量的指数矩界即得 (6)。

以 $\lambda S$ 作熵的变分下盖，(5) 至少为 $\lambda m c\delta/2-C m\lambda^2$，选 $\lambda$ 为 $\delta$ 的小固定倍，得到 $c' m\delta^2$。先送自由盒耗尽及格距零，左端因单臂项相消恰为[角组合 (3)](cusp.md)的三份线性组合。对固定 $\delta$ 除以 $\log H$，送 $H\to\infty$ 后 $m/\log H\to1/\log K$，故
$$
       b_X(2a)+b_X(2a+2\delta)-2b_X(2a+\delta)
                                    \ge c'\delta^2/\log K .
$$
再令 $\delta\downarrow0$，按[二次可微](cusp-slope.md)得 (1)。没有交换格面相对熵与连续相对熵，也不需要沿两臂的全部位移协方差逐点为正。

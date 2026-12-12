# 连续两半壁的单侧升高及横向密度

采用[全宽度对数位移 (1)–(5)](step-height.md)、[有号格胞](seam.md)、[交线位移核 (1)–(9)](step-kernel.md)的候选前提。$Z$ 是最近邻临界三维原格的任一固定磁切线，允许正常数换单位。$m_Z(w)$ 为零层 $x<0$ 正、$x\ge0$ 负时 $w=(x,y,z)$ 处的磁化，$z>0$。若将正半面或其一部分竖直升高 $\delta$，只在新钉区以外读磁化。

## 结论

对 $p=(-s,t)$，$s>0$，写 $v_R(p)=(\lfloor -Rs\rfloor,\lfloor Rt\rfloor,1)$。定义
$$
 \begin{aligned}
       U_Z(p,w)&=\lim_{R\to Z} R^3 u_R\Gamma_*(v_R(p),w_R),\\
       \rho_Z(s)&=\lim_{R\to Z} R\rho(\lfloor Rs\rfloor)
          =\lim_{T\to\infty}
                  \frac{U_Z((-s,0),(0,0,T))}{P_Z(0,0,T)} .
 \end{aligned}                                                       \tag{1}
$$
这些极限均存在，局部一致，$\rho_Z(s)\asymp s^{-1}$。给任一有界轴向长方形 $D$，闭包含于 $x<0$，设 $m_Z^{D,\delta}$ 是只升高 $D$ 内正底面的磁化，则
$$
     \left.\partial_{\delta+}m_Z^{D,\delta}(w)\right|_{\delta=0}
                = c_{\rm pl}\int_D U_Z(p,w)\,d^2p .               \tag{2}
$$
若整个正半面升高 $\delta$，磁化记 $m_Z^{\uparrow\delta}$，对 $|x|\le Lz$、$0<\delta< z/C_0$ 有
$$
 \boxed{\quad
      \frac{m_Z^{\uparrow\delta}(w)-m_Z(w)}
                         {-\delta\,\partial_x m_Z(w)}
         = \frac{c_{\rm pl}}{\kappa_*}
               \int_\delta^z\rho_Z(s)\,ds+O_L(1)
                    \asymp_L \log(z/\delta).
       \quad}                                                       \tag{3}
$$
因此此方向的右导数是正无穷，水平移动分界及在远离分界处竖移一片的导数则有限。这里并未假设或证明 $s\rho_Z(s)$ 跨所有 $Z$ 和 $s$ 为常数。

## 局部矩形

沿给出 $Z$ 的任一列，$U_Z$ 的原格候选在每个紧集均有一致正上下界。低点由[过渡 (8)](step-kernel.md)给高度第一层的三次幂，高点用清洁 Harnack。高点位置有一致连续模，按[交线核稿](step-kernel.md)的清洁相对投影。低点移动 $l\ll R$ 格时，用[局部权交换 (3)](step-height.md)，比较两枚低点对当前高点的协方差比与它们在完整正壁对同一很远高点的协方差比。内半径只需 $C(1+l)$，外半径为 $R$ 的小固定倍。完整正壁上后一个比送远后为一，低端水平平移等价于高端有界平移。故当前比为 $1+O(((1+l)/R)^\gamma)$。有局部一致的进一步极限，先记作 $U$。

固定 $\delta>0$ 足够小。原格把 $D$ 格胞化，其中尽可能取边长 $k=\lfloor\delta R\rfloor$ 的整格块，各块竖直添 $k$ 层正钉。用整块并从内外两侧夹住所要求的矩形。沿水平块表的全体字典序依次加钉。由[块稿 (5)](step-height.md)，每枚代价在磁化的 $u_R$ 单位下至多 $C(k/R)^3$，常数可依赖 $D,w$。此上盖允许有任意部分的先前正块。$D$ 边缘 $O(1/\delta)$ 枚块两近似的总差至多 $C\delta^2$，只须从内近似出发再加多出的整块。

在某块处令 $r$ 是其中心到 $D$ 边缘的格距离、到分界的格距离和高端高度的最小值。$r\gg k$ 时，[块稿 (4)](step-height.md)的标定仍成立，只须把误差改为 $O((k/r)^\epsilon)$。确实仅用距中心 $\sqrt{kr}$ 内的先前块，那里正是完整顺序，其余用[整块影响 (1)](block-log.md)即可。因此把各块的 $k^2$ 枚第一层站分别代入标定后平均，得
$$
         m_Z^{D,\delta}(w)-m_Z(w)
              =c_{\rm pl}\delta\int_D U(p,w)\,d^2p
                                        +O_{D,w}(\delta^{1+\epsilon}).
$$
这里先固定 $\delta$ 再令 $R$ 沿选定子列趋于无穷。由[有号表极限](seam.md)及[半空间截断](step-kernel.md)可读出左边，截断时在正、负两侧向下填实，所添矩形均在正侧。和式到积分由低点局部一致收敛。误差中取 $\epsilon<1$，第 $j$ 条靠近矩形边缘的块带有 $O_{D}(1/\delta)$ 枚块，按 $O(\delta^3 j^{-\epsilon})$ 求和即可，最外固定条数只用绝对上盖。

因为 $D$ 可以取任意内部矩形，右导数唯一确定连续函数 $U$，得 (2) 及 (1) 第一行。整个论证不需要预先给出某个正壁障碍物在切线上的容量极限。

## 过渡密度及对数项

对固定 $s$ 和充分大 $T$，由[一格稿 (4)](step-lift.md)有
$$
          R\rho(\lfloor Rs\rfloor)
            = \frac{R^3u_R\Gamma_*(v_{\lfloor Rs\rfloor,0},(0,0,\lfloor RT\rfloor))}
                    {R^2u_R\Gamma_*(e,(0,0,\lfloor RT\rfloor))}
                         [1+O((s/T)^\gamma)] .
$$
一格取整差异在低点的连续模内。分子分母对固定 $T$ 已知极限，左边在 $s$ 正紧集上一致有界且离零。令 $T\to\infty$ 得 (1) 第二行。沿任何 $s_R\to s>0$ 论证相同，故局部一致并有 $\rho_Z$ 连续。

现在令 $n=\lfloor Rz\rfloor$、$k=\lfloor R\delta\rfloor$，用[台阶稿 (1)](step-height.md)。由 (1) 第二行，
$$
               \sum_{d=k}^n\rho(d)\longrightarrow
                            \int_\delta^z\rho_Z(s)\,ds .
$$
[交线位移 (2)–(4)](step-kernel.md)中的同一行求和给
$R u_R[m_*(\lfloor Rx\rfloor-1,n)-m_*(\lfloor Rx\rfloor,n)]
\to-\partial_x m_Z(w)>0$，对 $y$ 用平移。左侧单边升高后的整面磁化由格胞图样截断取得。误差除以 $\delta(-\partial_x m_Z(w))$ 至多 $C_L$，用[交线稿 (9)](step-kernel.md)。量级下盖直接取原格的量级下盖。于是 (3) 成立。

最后 $\rho_Z$ 与磁场单位无关。若 $Z'=aZ(\lambda\,\cdot)$，$a,\lambda>0$，则
$$
                         \rho_{Z'}(s)=\lambda\rho_Z(\lambda s).
$$
因而对数响应的主项是沿伸缩轨道的积分
$\int_{\log\delta}^{\log z}\rho_{Z(e^t\,\cdot)}(1)\,dt$。得到正的被积量不意味着这个积分除以区间长后有极限，也不意味着它能确定整场。

# 各个实次幂的重权在底面上相互奇异

**条件证明，ising-c4-05。** 用[正幂重权 (1)–(4)](balance.md)、[振幅比较 (7)–(10)](../second.md)、[贴壁 (1)](../wall.md)及 t13s 的[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)。记 $\rho_a=\rho_{a,0}$，$\alpha(r)=a_{(0,1)}^\eta(r)$。取两个不同实数 $a,a'$。有 $\epsilon>0$ 使
$$
 \boxed{\qquad
   \frac{E_\pi\alpha(r)^{(a+a')/2}}
        {(E_\pi\alpha(r)^a E_\pi\alpha(r)^{a'})^{1/2}}
                  \le C r^{-\epsilon}\qquad(r\ge1).
 \qquad}                                                          \tag{1}
$$
故 $\rho_a,\rho_{a'}$ 在整张底面上相互奇异，$\omega_a,\omega_{a'}$ 也一样。该证明没有假设 $\log E\alpha(r)^a/\log r$ 有极限。单圈比的选择允许依赖 $a,a'$。

## 只读一圈的变量

对 $s<t<u<v$，取 $t=K s$、$v=K u$，$K$ 足够大固定，$u=B t$，$B$ 足够大。记
$$
           b(t,u)=\Gamma_\eta(\sigma_{z_t},\sigma_{z_u})/(g_tg_u).
$$
它与下列两项分别可比，
$$
            a_{z_t}^\eta(c u)/g_t,\qquad V_\eta(t,u)/g_u ,
$$
分别由[贴壁 (1)](../wall.md)和[振幅比较 (7)](../second.md)。前者不读距原点大于 $u$ 的底面，后者不读距原点小于 $t$ 的底面。因此把 $t\le |i|\le u$ 外的底面任意固定，所得只读这一圈的 $Y$ 与 $b(t,u)$ 逐图样可比，常数不依赖 $s,B$。

对 $N$ 足够大于 $v$，有
$$
      h_N(0,\eta)\asymp
               \alpha(c' s)\,Y\,V_\eta(v,N).                       \tag{2}
$$
确实 $b(t,N)\asymp b(t,u)b(u,N)$，下盖在 $z_u$ 处用清洁中转，上盖给定 $\Sigma_u$，两端振幅分别至多 $C g_t b(t,u)$ 和 $C g_N b(u,N)$。用[相乘 (9)](../second.md)在 $t$ 切开 $h_N$，并以固定倍 Harnack 调整 $\alpha(c' s)$ 和 $V_\eta(v,N)$，即得 (2)。$c'$ 取小于 $1/2$，下标取整并至少为一，起始 $s$ 可取大固定数。

对任意非负 $A$ 只读 $|i|\le s$，任意非负 $F$ 只读 $t\le |i|\le u$，由[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)先分离 $|i|\ge v$ 的因子，再分离内侧两项，(2) 得
$$
       \frac{E_{\rho_a}[A F]}{E_{\rho_a} A}
          \asymp_{a,K} \frac{E_\pi[Y^a F]}{E_\pi Y^a}.
                                                                    \tag{3}
$$
先在有限 $N$ 的倾斜下计算，再取极限。比较不依赖 $B$ 和过去事件的概率。分母假定为正。

## 两个分离的事件

按镜像差和轴向凸性，
$$
       E_\pi Y\asymp \frac{q_{u-t}-q_{u+t}}{g_t g_u}
           \asymp B^{-1}g_u/g_t\le C B^{-1-\alpha_0}
             \qquad(\alpha_0>1/2).
$$
由[平方稿 (10)](../second.md)，$E_\pi Y^2\asymp B^{-3}$。固定 $B$ 时 $Y$ 有仅依赖 $B$ 的统一正上下界，下盖沿清洁高度倍径 Harnack 即可。因此可取
$$
   L=\{Y\le C_1 B^{-1-\alpha_0}\},\qquad
   H=\{Y\ge c_1 B^{-3/2}\}
$$
使 $P_\pi(L)\ge1/2$，$P_\pi(H)\ge c_B>0$，前者用 Markov，后者用二阶矩下盖与上确界。对大 $B$ 两事件互斥。由 (3)，无论给定何种内侧过去，$\rho_a,\rho_{a'}$ 中这两事件的条件概率都有只依赖 $a,a',B$ 的正下界。

不妨 $a'>a$。在 $\pi$ 的 $Y^{a'}$ 与 $Y^a$ 倾斜中，$H$ 对 $L$ 的赔率比至少相差
$$
                 (c_1 B^{\alpha_0-1/2}/C_1)^{a'-a}.
$$
取 $B$ 足够大吞掉 (3) 的所有常数，两个条件赔率至少相差两倍。故对每个固定内侧过去，下一圈在两律下条件分布的总变差有统一正下界。其 Hellinger 亲和系数 $\sum_\omega\sqrt{p_\omega p'_\omega}$ 至多 $1-\delta$，$\delta>0$，由 Cauchy 直接得到。

## 连乘

从固定 $s$ 出发，令下一圈的内侧过去半径为前一圈的 $v$。逐圈只记落入 $L$、落入 $H$ 或两者都不落入这三种结果。给定这些结果构成的任一过去，(3) 仍适用。于是两种结果序列的亲和系数每步至少乘掉固定因子 $1-\delta$。完整半径 $r$ 的图样可读到 $c\log r-O(1)$ 圈，该图样上的亲和系数至多为结果序列的亲和系数。由[正幂重权 (3)](balance.md)，它与 (1) 左边双向可比，故得 (1)。全图样上亲和为零，结合[正幂重权 (1)](balance.md)中的有界正改权，即得所述奇异性。

沿不同格距的原问题没有改变幂次，故这里的奇异性本身不分辨两条磁切线。

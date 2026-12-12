# 配平响应的原格正幂增益

本页以[重排互补报告](order.md)和[两段附加漂移](record.md)代替[对数倍时间稿](delay.md)的早期全熵估计。取原格[中间尺度](../clock/window.md)的 $J(T)=J_{R,k}(T)$，按同一正高斯探针的真实标准差定单位。依赖[弱竖键下的局部比较](relative.md)、[单层局部后验](envelope.md)和[下尾 (7)](../clock/tail.md)中的候选输入。本页先固定整数倍率 $k$。

## 结论

存在 $c,\delta>0$ 和 $T_0<\infty$，使 $T_0\le T\le c R^3/u_R^2$ 时
$$
        \boxed{\qquad T J(T)\ge c\int_0^T J(s)\,ds,
                  \qquad J(T)\ge c T^{-1+\delta}.\qquad}          \tag{1}
$$
各常数可依赖 $k$。沿固定倍率的两场极限，按[固定时段传递 (9)](../limit/transport.md)同样成立，时间无上限。此处是原配平时钟本身的下盖，辅助报告的顺序没有改变它。$\delta$ 未接近一，不能与[历史上盖 (1)](../clock/window.md)直接矛盾。

## 可用的时刻

用[分段漂移稿](record.md)的 $Y(s)=\int_0^s J(t)dt$。在 $0\le s\le T$ 中，只使用
$$
           \mathcal S=\{s:Y(s)\le2T J(s)\}.
$$
因为在其补集 $J(s)<Y(T)/(2T)$，故
$$
                     \int_{\mathcal S}J(s)ds\ge Y(T)/2 .            \tag{2}
$$
这一步允许相当一部分时间内响应很快下降，不预设正幂的结论。

取 $L_h=L_{*,h}$ 按[单位稿](unit.md)，$\lambda_h=h^3 L_h^2$。$h=m/R\le1/64$ 取满足 $T\lambda_h\le\epsilon$ 的最后一档二幂正整数 $m$。由[增益稿 (4)](gain.md)，$T\lambda_h\ge c'\epsilon$，且 $h\to0$。$\epsilon$ 在固定全部局部几何后取足够小。$T$ 的上界常数随后取小，保证 $m=1$ 可用。

## 真正的布朗参考

取 $s\in\mathcal S$ 和[重排 (6)](order.md)的 $Q_s$，位置 $i$ 与附加目标 $z$ 如[漂移稿 (1)–(3)](record.md)。在该概率下由第一段及第二段各自的创新构造两层噪声
$$
   N_j=\sqrt v\int_0^T v_t(j)d\widetilde B_j(t)
       +\sqrt v\sum_n\int_0^T I_{j,n}(t)u_t(j)d\widetilde B'_{j,n}(t).
$$
**给定标签与目标，$N$ 恰为两层独立的白噪声质量，每个细胞方差 $vT$。** 确实，给定第一段后，
$$
          dW''_j(t)=\sum_n I_{j,n}(t)d\widetilde B'_{j,n}(t)
$$
是独立标准布朗运动，因为此时档集合已确定且各时间位置恰属一档。该条件律不再依赖第一段，故它与第一段独立。现在只在原时标 $t$ 上将 $(\widetilde B,W'')$ 按 $v_t,u_t$ 正交变换。系数在第一段自身的过滤中可预测，所以全括号给出所称的高斯律。这里没有将重排用的档号当作第一段的可预测量。

## 两段后验均值的局部控制

目标是给[重排 (3)](order.md)的实际末值 $y$ 与噪声的差估计
$$
 \boxed{\qquad E_{Q_s}\sum_{j\in B_i}(l_{ij}+l_{zj}) |y_j-N_j|
                               \le C_M\sqrt\epsilon .\qquad}        \tag{3}
$$
$B_i$ 为 $i$ 周围固定倍 $M h$ 盒与 $D$ 的交，可以扩大固定倍以纳入母胞。记 $b_j=l_{ij}+l_{zj}$，$|\cdot|$ 对两层取绝对值之和。下面重复[局部漂移稿](local.md)的自由盒比较，但此处两段都有自己的附加漂移，且第二段按档运行。

取更大的完整两层立方 $\Lambda$，$B_i$ 在其中央半盒。几何可由 $i$ 确定，边长是 $h$ 的固定倍数，$D$ 外无报告。对两层的自由盒图输入同样的第一段路径和同样的重排互补路径，所有方向和档号都保持已给值。写 $n(j)$ 为当前局部均值，$m(j)$ 为全图的未定权后验均值，$d_j$ 为距盒壁的深度至少取 $1/R$。由[弱竖键估计](relative.md#小盒中的弱竖键)，对任意路径，
$$
        |m(j)-n(j)|\le C_M L_{d_j},\qquad
          |\operatorname{Cov}_{\rm loc}(\Xi_j,\Xi_r)|\le C_M l_{jr}^2 .
                                                                    \tag{4}
$$
竖键总密度至多 $T$，故两段所有时刻都适用。第一式用固定外部图样与自由边界的共同上、下界，亦可在深度同阶内盒上比较。为核对取整，最靠壁的站可用固定 $k$ 下的单站振幅。

第一段取 $c_t(r)=v_t(r)$、$O=Z$，第二段第 $n'$ 档取 $c_t(r)=I_{r,n'}(t)u_t(r)$、$O=K_{r,n'}$。局部均值按有限指数表微分为
$$
 dn(j)=\sum_{r\in\Lambda\cap D}\sqrt v\,
     \operatorname{Cov}_{\rm loc}(\Xi_j,c_t(r)\cdot\Xi_r)
                     [dO_r-\sqrt v\, c_t(r)\cdot n(r)dt].
$$
将全图的未定权漂移、[漂移稿 (3)](record.md)中的附加漂移和该稿的布朗运动代入。从零初值到两段的任意时刻，逐类估计如下。

* 布朗项。对每个 $j\in B_i$，两段各自的总括号至多 $C_M T h^3 L_h^4$。这是 (4)、$\sum_{r\in\Lambda}v l_{jr}^4\le C_M h^3L_h^4$ 及每个位置各段总时长至多 $T$。分别用鞅最大值界，第一段条件于标签，第二段还可条件于完整第一段。上确界的期望至多 $C_M\sqrt\epsilon L_h$。
* $m-n$ 项。用 $\sum_{r\in\Lambda} v l_{jr}^2 L_{d_r}\le C_M h^3 L_h^3$，近 $j$ 部分用二点行和，远处按深度求和。故总变差至多 $C_M T h^3L_h^3$。
* 附加漂移项。在中央各 $j$ 按 $v b_j$ 求和，再交换积分。由 $3b<3$ 和 Hölder，$\sum_{j\in B_i}v b_j l_{jr}^2\le C_M h^3 L_h^3$。对 $\Lambda\cap D$ 用[漂移稿 (3)](record.md)中空间权为一的情形，故加权总变差的期望至多
  $$
                  C_M h^3 L_h^3[T h^3 L_h+\sqrt{T h^3}]
                                           \le C_M h^3 L_h^2\sqrt\epsilon .
  $$

由 $\sum_{j\in B_i}v b_j\le C_M h^3 L_h$ 及 (4)，得到
$$
           E_{Q_s}\sum_{j\in B_i}v b_j
               \sup_{\text{两段时刻}} |m(j)|\le C_M h^3 L_h^2 .    \tag{5}
$$
两段时刻的上确界取各自最大值。对 (3) 所需的差，代入两段创新表示，普通漂移部分由 (5) 再乘 $2T$ 支付，附加漂移部分直接用[漂移稿 (3)](record.md)中 $b_*=L_h$ 的版本。得到 (3)。未对平均后的漂移额外取独立性假设。

## 从一对位置到传递

取 $K^e_{iz}$ 为对实际两层末值作各自普通后验的协方差，$K^{e,o}_{iz}$ 只保留 $B_i$ 内的报告。零场 $K^e_{iz}(0)\ge c_0 L_h^2$，常数在此处可依 $k$。先选 $M$ 大，在两层用[任意外部场比较 (4)](envelope.md)，$|K^e_{iz}-K^{e,o}_{iz}|\le c_0 L_h^2/8$。将 $B_i$ 外的报告全部置零。按[三阶界 (6)](envelope.md)沿 $y$ 与 $N$ 之间直接积分，再用 (3)，
$$
 E_{Q_s}|K^{e,o}_{iz}(y)-K^{e,o}_{iz}(N)|
                                 \le C_M\sqrt\epsilon\, L_h^2 .
$$
这里真实报告与纯噪声无需有序。对 $N$ 用[纯高斯基准 (3)](delay.md)，得到 $E_{Q_s}|K^{e,o}_{iz}(N)-K^e_{iz}(0)|\le C_M\sqrt\epsilon L_h^2$。按条件于标签和目标的高斯律计算即可。选 $\epsilon$ 充分小，两层合起来得
$$
            E_{Q_s}\min(K^X_{iz},K^Y_{iz})\ge c L_h^2 .
$$
按 $z$ 的条件均匀抽取和环带体积，回到[重排 (7)](order.md)得
$$
              J(T)\ge c h^3L_h^2 \int_{\mathcal S} J(s)ds .
$$
用 (2) 与 $T\lambda_h\asymp\epsilon$ 即得 (1) 第一式。最后 $T Y'(T)\ge c Y(T)$，$Y(T_0)$ 有统一正下界，积分再代回即是 (1) 第二式。

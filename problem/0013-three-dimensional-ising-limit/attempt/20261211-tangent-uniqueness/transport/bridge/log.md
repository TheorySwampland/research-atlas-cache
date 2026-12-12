# 整胞高斯报告传回真实自旋只损一个对数

沿用[整胞稿](cell.md)的记号与[一致集中](uniform.md)的工作输入。$s=g_k$，$a=g_R$，$b=g_S/s$，$S=kR$。两份原图按各自的方差单位作同向 $\pm f$ 倾斜。$K$ 为粗标精度一、细标精度 $1/(k^3s^2)$ 的有序报告费用，$J$ 为一枚粗站与整胞细原站对应的有盖费用。两种费用都按胞平均，尚未除以 $a+b$。

**结论。** 存在 $R_0(f)$，使所有 $R\ge R_0(f)$、$k\ge1$ 满足
$$
  \boxed{\qquad
         \frac{c K}{1+\log(1+(a+b)/K)}\le J\le K .
   \qquad}                                                         \tag{1}
$$
$K=0$ 取下盖为零。常数与 $k$ 无关。对[同单位子胞](balance.md)也有
$$
  \boxed{\qquad
       \frac{c\mathcal K}{1+\log(1+1/\mathcal K)}
                     \le\mathcal J\le\mathcal K .
  \qquad}                                                          \tag{2}
$$
本页代替[整胞稿 (1)](cell.md)中的十五次幂，额外用到了有序边界的相对投影和二点的空间梯度。

## 一份覆盖整个格胞的递增势

取细格胞 $B$，每个 $j\in B$ 的配对远区 $A_j$ 如[整胞稿 (4)](cell.md)。关注的点对集为
$$
              \mathcal P=\{(j,l):j\in B,\ l\in A_j\}.
$$
有 $G_{jl}\ge c_0 s^2$，$c_0>0$ 固定。$k$ 有界时也允许 $j=l$。对细格观测取精度 $t=\epsilon/(k^3s^2)$。用 $U$ 表在 $B$ 周围固定半宽 $L k$ 内的全部观测，$L$ 足够大。写 $C_{jl}^0(z_U)$ 为只在 $U$ 施加报告值、别处零场的截断二点。以下 $C_{jl}^{\rm full}(z)$ 仍表示正端原场再叠加**全部**报告场。

对任意实报告，
$$
         |C_{jl}^{\rm full}(z)-C_{jl}^0(z_U)|
                                  \le c_0 s^2/4 .                   \tag{3}
$$
取 $R_0,L$ 充分大即可。事实上，撤去 $U$ 外的报告用[外场变化 (3)](variation.md)，支付 $C g_{Lk}g_k$。撤去原场 $h$，由[三点界 (3)](uniform.md)及[正窗求和](../thinning.md)支付
$$
              C g_k\sum_x (G_{jx}+G_{lx})h_x\le C g_k g_S .
$$
先取 $L$，再取 $R_0$。有界 $k$ 的近点与重合点调常数。这里的上盖在全部中间报告值上都成立。

以 $Q=N(0,tI_U)$ 为纯噪声参考。令
$$
 \begin{aligned}
 D_{jl}(z)&=\big(G_{jl}-C_{jl}^0(z)\big)/s^2,\qquad d_0=c_0/8,\\
 P_{jl}(z)&=C_1 s^{-1}\sum_{x\in U}(G_{jx}+G_{lx})z_x,\\
 F_+(z)&=\left(\max_{(j,l)\in\mathcal P}
                       \{D_{jl}(z)+P_{jl}(z)\}-d_0\right)_+,\\
 F_-(z)&=\left(\max_{(j,l)\in\mathcal P}
                       \{D_{jl}(z)-P_{jl}(z)\}-d_0\right)_+.
 \end{aligned}                                                     \tag{4}
$$
由[三点界 (3)](uniform.md)，取 $C_1$ 足够大，$D_{jl}+P_{jl}$ 与 $P_{jl}-D_{jl}$ 在每个 $x$ 的偏导数均至少为 $(G_{jx}+G_{lx})/s$。对 $x\in B$，这至少为 $c s$。故 $F_+$ 递增，$F_-$ 递减。只要 $F_+>0$，沿任一有序路径，$F_+$ 的增长率至少为 $c s$ 乘当前胞内各标增长率之和。若 $F_->0$，则 $-F_-$ 满足同一增长率下盖。这两个判断与最大值由哪一对给出无关。可逐项在时间上积分，也可对有限个绝对连续函数的最大值取几乎处处导数。

若有任何一枚配对的完整截断二点小于 $c_0 s^2/2$，由 (3) 得相应的 $D_{jl}>c_0/4$，故 $F_+$ 与 $F_-$ 至少一者严格正。称这种时刻为坏时刻。于是对任意两端有序报告间逐坐标非减的分段线性路径，
$$
       s\sum_{j\in B}\int {\bf1}_{\rm bad}\,dz_j
        \ \le\ C\big[\Delta F_+(Z_U)-\Delta F_-(Z_U)\big] .       \tag{5}
$$
不需最大值的标刚好是当前改变场的标。这一点免除了对 $k^3$ 个起点各收一笔独立费用。

## 只对实际报告的两端收费

在纯噪声 $Q$ 下，由[一致集中 (1)–(2)](uniform.md)，两份势中任一非零的概率至多为 $C e^{-c/\epsilon}$。而 $0\le D_{jl}\le C$，$\max |P_{jl}|$ 的四阶矩一致有界，故
$$
                 \|F_\pm\|_{2,Q}\le C e^{-c'/\epsilon}.
$$
让 $Z^\pm$ 各有真实端点的精度 $t$ 报告边际。按[局部似然 (2)](deficit.md)，对足够小的固定 $\epsilon_0$，$0<\epsilon\le\epsilon_0$ 时有
$$
                \|\Lambda_+-\Lambda_-\|_{2,Q}
                                    \le C_L b\sqrt\epsilon ,
$$
因为 $U$ 半宽为固定倍 $k$，且可取 $R_0$ 充分大。故在 (5) 中取期望得
$$
 \boxed{\quad
        s E\sum_{j\in B}\int{\bf1}_{\rm bad}\,dz_j
                   \le C\epsilon b\, e^{-c/\epsilon} .
 \quad}                                                             \tag{6}
$$
这里已在调整 $c$ 后吸收 $\epsilon^{-1/2}$。单以纯噪声小概率乘两份记录的振幅会丢失 $b$，按两端的有号似然差计费才保留它。

## 两份仪器一起降精度

给定任一原报告有序计划，按[整胞稿](cell.md)将细报告乘 $\epsilon$ 再补两端共用的噪声。粗报告也同样改成
$$
          \widehat U_i^\pm=\epsilon U_i^\pm+
                              \sqrt{\epsilon(1-\epsilon)}\,G''_i .
$$
因此粗站新精度为 $\epsilon$，有 $\Delta\widehat U_i=\epsilon\Delta U_i$。按该稿 (3) 分配粗站的 $\Gamma$ 长度时只保留 $[-1,1]$ 内部分，此处 $\Gamma'$ 有固定正下界。由[高斯尾费 (4)](segment.md)用 $T=\epsilon$，每胞平均被丢掉的报告长度至多为 $C\epsilon a e^{-c/\epsilon}$。故配到的总长度按胞平均至少为
$$
                  c\epsilon K_{\rm plan}
                        - C\epsilon a e^{-c'/\epsilon}.
$$
$K_{\rm plan}$ 表原计划达到的费用。被丢掉的区间仍按序走完，只不收取正收益。

对每一小段按[整胞稿 (4)–(5)](cell.md)构造远区流。沿该段只在非坏时刻使用 $C_{lj}^{\rm full}\ge c_0 s^2/2$。对段长 $\delta=s\,\Delta z_j$，配到的预期有盖费用至少为
$$
                c\delta-C s\int_{\rm segment}{\bf1}_{\rm bad}\,dz_j .
$$
这是因为未加盖的一阶收益按非坏长度计，而加盖时的二阶余项仍按全部段长乘任意小的固定数收取。先固定足够大的截断高度即可。各段的计划选定后再按中间产品边际串接。结合 (6) 汇总、补回真实原站并取上确界，得到
$$
         J\ge c\epsilon\left[K-C(a+b)e^{-c'/\epsilon}\right].
                                                                    \tag{7}
$$
这里不再要求 $R\ge \epsilon^{-1}$，只须 $R\ge R_0(f)$。取 $\epsilon$ 为 $[1+\log(1+(a+b)/K)]^{-1}$ 乘充分小的正常数，得 (1)。[子胞比较](balance.md)仍可逐胞把 $k$ 换成 $m$，用 $S/m\ge R$，并以一枚有界耦合的粗叶替代粗自旋。此时两响应单位一致可比，得 (2)。

(7) 还可直接用于较低精度的原始报告。若两份报告初始精度已为 $\epsilon,\epsilon/(k^3s^2)$，就在 $K$ 的定义中把两种位移都除以 $\epsilon$。证明从分配 $\Gamma$ 长度开始相同。本文仍未给出任意多层的报告下盖。

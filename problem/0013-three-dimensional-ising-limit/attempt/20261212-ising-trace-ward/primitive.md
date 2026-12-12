# 一份固定有限力的原函数判据

Lacia，`ising-trace`。同一题定最近邻临界无限自由态。采用[固定定标](unit.md)、[迹导数 (1)–(6)](force.md)和[面强 Markov 与拼接](plane.md)的候选前提；最后一节另用[速度 (1)–(6)](speed.md)所列上游。结论不假设有尺度协变的切线。

## 最简单的一份原格读数

以 $\Pi=\{x_3=0\}$，$P$ 为层转移，令
$$
 \begin{aligned}
    W&=-3\sum_{i=1}^3\delta_i B_{i3},\quad
      \delta_i=(\tau_{e_i}-\tau_{-e_i})/2,\qquad
      K(n)=-E[W(0)W(ne_3)],\\
    w_k&=E[W(k e_3)\mid \sigma_\Pi],\qquad
    \Phi_{\rm tr}=-2\sum_{j=0}^\infty w_{d+2j},\qquad d\ge4 .
 \end{aligned}                                                       \tag{1}
$$
$d$ 是任一固定整数，$B$ 用[固定定标 (1)](unit.md)，与磁场 $\Phi$ 区分。$W$ 为一枚固定有限读数。$\Phi_{\rm tr}$ 是一张面上的有界连续函数。事实上[固定稿](fixed.md)、[面元稿](face.md)、[固定定标 (8)](unit.md)和分离相对密度如[半线稿](line.md)给 $\|w_k\|_\infty\lesssim k^{-3}$，反射给 $\|w_k\|_2^2=K(2k)\lesssim k^{-8}$。连续性用[面稿](plane.md)的条件核。由于 $W$ 关于第三镜为奇，反射两端得**精确**公式
$$
 \boxed{\begin{aligned}
    C_{\rm tr}(n,y)&=E[\Phi_{\rm tr}\,\tau_{(y,n)}\Phi_{\rm tr}]
          =4\sum_{k\ge1} k\,K(n+2d-2+2k,y),\\
    K(t,y)&=-E[W(0)W((y,t))]\qquad (n\ge0).
 \end{aligned}}                                                      \tag{2}
$$
写 $K(t,0)=K(t)$。反射放负侧和正侧是相加的距离，$j+j'=k-1$ 恰有 $k$ 种。由[迹导数稿](force.md)的全方向差分上盖，$|K(t,y)|\le C(1+t+|y|)^{-8}$。这已经足以绝对收敛并给 $|C_{\rm tr}|\lesssim(1+n+|y|)^{-6}$。两种轴向核皆非负。两点的计算只需要一个有限模板在直线上的四自旋相关，消去了[半线旧版](line.md)的逐档定标与滤波。

## 分离预测精度

写 $C_R(x)=E[A_R(0)A_R(x)]$，$A_R$ 为[迹导数稿](force.md)的幂宽迹单元。对 $x=(y,n)$，$n\ge0$，$|x|\asymp R$，某个 $\epsilon>0$ 有
$$
            C_{\rm tr}(n,y)=C_R(x)+O(R^{-6-\epsilon}).             \tag{3}
$$
具体令 $x'=x+(2d-2)e_3$，将 (2) 截到 $m=\lfloor R^{1+\epsilon_0/2}\rfloor$，尾部 $O(m^{-6})$。按[迹导数 (6) 和长区间](force.md)，
$$
 \begin{aligned}
    4\sum_{k=1}^m k K(n+2d-2+2k,y)
      &=4\sum_{k=1}^m k\,\delta_3^2 C_R(x'+2k e_3)+O(R^{-6-\tau})\\
      &=C_R(x')-C_R(x'+2m e_3)\\
      &\quad +m(C_R(x'+(2m+2)e_3)-C_R(x'+2m e_3))
                                                  +O(R^{-6-\tau}) .
 \end{aligned}
$$
最后两个末端项均为 $O(m^{-6})$，固定起点偏移付 $O(R^{-7})$，得 (3)。由[单元稿](cell.md)的幂宽版和[定标稿 (4) 后](unit.md)，沿每条实际列
$$
      R^6 C_{\rm tr}(n,y)=b_X(|x|/R)+o(1) .                         \tag{4}
$$
也可不借幂精度，直接用 (2) 和连续核的二阶导极限。对 $R^8 K([Rt],[Rz])$ 的极限为 $\partial_t^2 b_X(\sqrt{t^2+|z|^2})$。积分两次从无穷远返回即得 (4)，原格尾上盖足用。

同一函数对任意固定且全在单侧正距的光滑磁窗积 $G_R$ 有
$$
        R^3 E[\Phi_{\rm tr}G_R]\longrightarrow
                               \langle\Theta(0)G\rangle .           \tag{5}
$$
例如全在正侧时，每项为 $2 E[W(-(d+2j)e_3)G_R]$。与 $R$ 比例有界时，把 $W$ 的差分移到各磁窗的共同平移上，[固定定标 (1)](unit.md)的分离配对及守恒给 $R^4$ 乘积的极限 $\partial_t\langle\Theta(t e_3)G\rangle$，$t\le0$。包括下端 $t=0$ 在内均有固定间距。远尾用 $\|w_k\|_2\lesssim k^{-4}$ 和磁窗二次上盖。故按步长 $2/R$ 积到零，得 (5)。全在另一侧时反射。没有推断接触公式。

## 与原格报告版的定量替换

对任意给定 $N$，可把[速度稿](speed.md)的报告函数 $F_{\rm rep}$ 的固定 $a_*$ 取足够大，得到
$$
  \left| E[F_{\rm rep}(0) F_{\rm rep}(ne_3)]
                         - C_{\rm tr}(n,0)\right|
                      \le C_N n^{-6}(\log n)^{-N}.                  \tag{6}
$$
选报告面的法向也为第三轴。按[速度稿 (1)](speed.md)先换成两份对数宽单元。在分离小窗比较幂宽和对数宽，先从 $n^{1-\lambda}$ 逐倍换到 $n(\log n)^{-a_*}$。按[固定定标 (4)](unit.md)的证明，最后一步的 $h^\eta$ 至多 $C(\log n)^{-a_*\eta}$，全部平移损失为 $O(n^{-\epsilon})$，截断任意幂可取。两端均保持 $C^2$ 窗，按[单元稿第二步](cell.md)去窗，得 $n^6$ 倍的自配对差至多 $C_N(\log n)^{-N}$。再用 (3)。也可只用对数版，把 (3) 中长区间截在 $n(\log n)^M$，先使 $6M>N$，再令 $a_*$ 大到吸收此段内所有固定对数幂损失，用[迹导数稿](force.md)的对数版本即可。

## 对完整 C 和纯幂的检验

由 (2) 和 $K$ 在足够大距离非增，
$$
        c n^2 K(4n)\le C_{\rm tr}(n,0)
                \le C \sum_{l\ge0} (2^l n)^2 K(2^l n)
                            \qquad(n\gg d).                         \tag{7}
$$
下界取 $k$ 在 $[n/2,n]$，上界按 $n+2d-2+2k$ 的二幂层。令
$$
                         a_j=2^{4j}\sqrt{K(2^j)}
$$
只从足够大 $j$ 开始。由 (7)，$2^{3j}\sqrt{C_{\rm tr}(2^j,0)}$ 下盖 $c a_{j+2}$，上盖 $C\sum_{l\ge0}2^{-3l}a_{j+l}$。用 (6) 转达给报告版，差的绝对值至多 $C_N j^{-N/2}$，任取固定足够大 $N$。故在[速度稿](speed.md)的相应前提下，
$$
 \boxed{\begin{aligned}
        \sum_j a_j<\infty &\quad\Longrightarrow\quad \text{完整 C},\\
        \sum_j j a_j<\infty &\quad\Longrightarrow\quad
                                      \text{完整 C 及 Atlas \#13}.
 \end{aligned}}                                                      \tag{8}
$$
两项均不需要 07 的解析共轭及近固定点停留。加上[速度稿第 3 项](speed.md)所列的较强前提后，C、$n^8 K(n)\to0$、$\sum a_j<\infty$、$\sum n^7 K(n)<\infty$ 等价。后一个和只按大 $n$ 算。特别对直接的四自旋输入 $K(n)\le C n^{-8}(\log n)^{-p}$，$p>2$ 或 $p>4$ 分别足够 (8) 两个结论。现有的 $O(n^{-8})$ 未给这个对数增益。

## 归一化的一个简化

只想检验 (8) 或 $\lim n^8 K(n)=0$ 时，可把 $W$ 乘任意固定非零常数。实际只剩 $l_D/l_F$ 一个参数。它也不能随 $n$ 调。下页[消去相对常数](minimum.md)用两项的反射 Gram 矩阵直接消去它。

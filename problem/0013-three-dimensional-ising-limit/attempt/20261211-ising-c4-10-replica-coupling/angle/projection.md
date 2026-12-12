# 早期记录上的局部磁首项

采用[中间尺度](../clock/window.md)的整数 $R,S=kR$、单位盒 $D$、$X,Y,F,A$ 及其正交补全。用 $X,Y$ 表物理密度，$a_s,b_s$ 为物理密度的配平响应，即该稿细胞坐标响应除以细胞体积的平方根。为避免同盒宽混淆，写 $H_0=E F_+=E F_-$。本页先固定 $k$，允许所有常数依赖 $k$。原格用 t13s 的[有号首项 (1)](../../20261211-tangent-uniqueness/higher/signed.md)、[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)、[实场比较](../../20261211-tangent-uniqueness/box/posterior.md)及其候选前件，不用临界尺度律。

## 量级与结论

取 $1/R\le h\le1$，$B\subset D$ 是粗胞并，体积 $|B|\asymp h^3$，直径至多 $C_0 h$。置
$$
   L_d=u_R g_{1\vee\lfloor Rd\rfloor},\qquad
   \lambda_d=d^3 L_d^2,\qquad
   M_B^X=X(\mathbf1_B)/|B|,\quad M_B^Y=Y(\mathbf1_B)/|B|.
$$
$1/R\le d\le C$ 时，另一层的 $u_S g_{1\vee\lfloor S d\rfloor}$ 与 $L_d$ 可比，$L_d\lesssim d^{-b}$，$1/2<a\le b<3/4$。用 $\mathcal R^X,\mathcal R^Y$ 表[补全 (2)](../clock/completion.md)的完整报告，记成随机格胞测度，因而在未定权的真实试验中其增量是
$$
        d\mathcal R^e_s(z)=\Xi_e(z)\,dz\,ds+dW_s^e(z),
              \qquad \Xi=(X,Y).
$$
坐标 $W^e_s(B')$ 的方差为 $s|B'|$，两层和不交细胞独立。$\mathcal Z_s$ 只读配平报告，$E_s$ 表给定它的期望。

令 $G$ 为任一局部读数，可读两层真信号和 $\mathcal R^X_T,\mathcal R^Y_T$ 的末值，支撑限在 $B$ 附近半径 $C_1h$ 的区域，不读报告路径。对某个 $\gamma>0$，有确定实数 $c_X,c_Y$ 满足
$$
 \begin{aligned}
 |c_X|+|c_Y|&\le C L_h^{-1}\|G\|_1,\\
 \left\| E_s(FG)-c_X E_s(F M_B^X)-c_Y E_s(F M_B^Y)\right\|_2
   &\le C\|G\|_4
     \left[ L_h^{-1} h^\gamma(1+\sqrt s)+\sqrt{s/T}\right],
                               \qquad 0\le s\le T.                 \tag{1}
 \end{aligned}
$$
所有范数按未定权真试验。尤其在 $T\lambda_h\asymp1$ 时，方括号可用 $C L_h^{-1} h^\gamma (1+\sqrt s)$ 上盖，调小 $\gamma$ 即可。这里系数前的常数与 $T\lambda_h$ 无关，后一种写法的**误差**常数才需这项依赖。

## 撤去末值中的早期噪声

写 $G_0=E[G\mid\Xi]$，它仍只读同一区域。给定信号后，$\mathcal Z_s$ 由两份完整报告的历史到 $s$ 决定。有限表中反解
$$
               dZ_i=p_i\,d\mathcal R_i^X-q_i\,d\mathcal R_i^Y
$$
时使用正交坐标。系数由配平记录的有限表状态给出，局部 Lipschitz 与不爆破见[有限表](../clock/terminal.md)，故可用强解。配平记录与完整报告均保留于同一真实试验。令 $\mathcal A_s$ 表完整报告历史。给定 $\Xi$ 后，$W_s/\sqrt s$ 与 $W_T/\sqrt T$ 的相关为 $\sqrt{s/T}$，给出 $W_s$ 后此前的桥不再增添信息。对标准高斯展开正交 Hermite 多项式，一切正阶项的条件算子范数至多 $\sqrt{s/T}$，各阶 $j$ 的系数为 $(s/T)^{j/2}$。故
$$
 \|E_s[F(G-G_0)]\|_2^2
   \le E\big[F^2\,(E[G\mid\Xi,\mathcal A_s]-G_0)^2\big]
   \le (s/T) E[F^2 G^2]\le C(s/T)\|G\|_4^2 .                    \tag{2}
$$
这一步不按格点数累积误差。$s=0$ 时单独取零。

## 去掉磁荷

取 $c_X$ 为 $E[G_0\mid X]$ 在第一层的远端磁荷除以 $u_R$，$c_Y$ 同理。此处信号可补全到两张全格，给出全部相应层也得到同一个局部函数。由有号首项，两个系数满足 (1) 第一式，两个块平均在本层的磁系数均为一。令
$$
              U=G_0-EG_0-c_X M_B^X-c_Y M_B^Y .
$$
则 $\|U\|_4\le C\|G\|_4$，用二点行和与 Wick。令 $\mathcal E_d$ 是两层距 $B$ 中固定中心至少 $d$ 的原自旋资料，位置可取各自胞中心。对 $C_2 h\le d\le C_3$，$C_2$ 足够大且 $C_3$ 固定，存在 $\gamma_0>0$ 使
$$
      \|E[U\mid\mathcal E_d]\|_\infty
             \le C \frac{L_d}{L_h}(h/d)^{\gamma_0}\|G\|_4 .       \tag{3}
$$
确实，两层条件密度比各用[有号首项 (1)](../../20261211-tangent-uniqueness/higher/signed.md)，因独立而相乘。常数项及单个磁首项被 $U$ 的中心化与两枚零磁荷消去，两层的交叉项由 $(L_d/L_h)^2\lesssim (L_d/L_h)(h/d)^a$ 支付。格中心差由扩大固定倍缓冲吸收。允许给出完整无限外部，先用有限图样的界，再用条件鞅极限。

对 $0<\gamma<\min(\gamma_0,3/2-2b)$，有加强式
$$
        \|E[F U\mid\mathcal E_d]\|_2
             \le C L_h^{-1} L_d (h/d)^\gamma\|G\|_4 .              \tag{4}
$$
$F$ 在 $d$ 外的部分用 (3) 与一致二阶矩。盒内按半径 $l=2^{-j}d$ 分壳，直到 $l\asymp C_2 h$。一层的两层总磁量 $F_l$ 指中心距在 $[l/2,l)$ 的部分，故 $F_l$ 对 $\mathcal E_{l/2}$ 可测，$\|F_l\|_2\le C l^3 L_l$。条件化到 $\mathcal E_{l/2}$ 再用 (3)，该壳项的范数至多
$$
              C\|G\|_4 L_h^{-1} l^3 L_l^2(h/l)^\gamma .
$$
最后的内芯用 $\|F_{\rm in}\|_4\|U\|_4\le C h^3 L_h\|G\|_4$。因 $3-2b>\gamma$，内壳和至多 $C L_h^{-1}d^3 L_d^2(h/d)^\gamma\|G\|_4$，不大于 (4) 右侧的固定倍数。这一步特意保留 $F$ 在小盒内部的项。

## 逐壳读完整报告

从固定 $d_0$ 大到覆盖 $D$ 开始，自外向内按半径二分，逐壳给出截至 $s$ 的完整报告。每次只在当前壳上重新走一次从零到 $s$ 的普通观测时间。先给出的外壳是固定附加实场。对当前壳 $[d/2,d)$，将待预测变量 $FU$ 换为 $V=E[FU\mid\mathcal E_{d/2}]$ 不改变该步前后的条件均值，因为所用信号及独立仪器都在外面。任意部分记录下，壳内信号正交坐标的协方差算子范数至多 $C d^3 L_d^2$。这是任意实场的零场逐项控制与行和，若一个原站重复，只按该站总格胞体积计。由 Cauchy，对当前后验，
$$
   \sum_{i\in\text{壳}}\operatorname{Cov}(V,\Xi_i)^2
                     \le C d^3 L_d^2 \operatorname{Var}(V)
$$
其中 $\Xi_i$ 采用正交坐标，左侧两层均计入。创新鞅等距和 (4) 给该步的二次范数增量上盖
$$
       C\sqrt s\,d^{3/2} L_d\|V\|_2
           \le C \|G\|_4 L_h^{-1}\sqrt s\,
                       d^{3/2} L_d^2(h/d)^\gamma .                  \tag{5}
$$
最末内芯合成一步，用 $V=FU$ 的一致二阶上盖，费用至多 $C\sqrt s\,h^{3/2} L_h\|G\|_4$。因 $3/2-2b>\gamma$，(5) 的二幂和与末项均为 $O(\|G\|_4 L_h^{-1}\sqrt s\,h^\gamma)$。初值 $|E FU|$ 由 (4) 在固定半径上盖。于是
$$
    \|E[FU\mid\mathcal A_s]\|_2
               \le C\|G\|_4 L_h^{-1}(1+\sqrt s)h^\gamma .
$$
较大的 $h$ 用四阶界调整常数。再投到 $\mathcal Z_s$，使用 $E_s F=0$ 和 (2) 便得 (1)。

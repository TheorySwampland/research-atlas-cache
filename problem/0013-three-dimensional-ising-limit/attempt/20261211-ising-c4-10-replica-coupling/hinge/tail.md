# 外层移远后恢复磁荷的比例

继续[两半径稿 (6)](transfer.md#一条完整轨道给出的分解)。证明若对一枚实际切线 $X$ 的每一份有限图样 $A$ 有
$$
            dr\,d_s\phi_X^A(r,s)=k_A(r/s)\,dr\,\rho_X(ds),
                 \qquad 0\le k_A\le1 ,
 \tag{1}
$$
则 $X$ 对所有方差一伸缩固定。不要求基准外域的磁化 $M_X$ 有已知斜率。

另采用 t13s 的[有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[偶融合](../../20261211-tangent-uniqueness/fk/fusion.md)、[远端磁荷](../../20261211-tangent-uniqueness/transport/charge.md)、t13v 的[硬钉磁荷 (1)–(2) 及全律恢复](../../20261211-ising-kac-fold/extremal/capacity.md)。以下按候选输入使用。$A$ 是有限枚互离等大闭立方之并，离观测站有正距。公式 (1) 在有理图样上即足够。

## 基准外域远去

记
$$
     L_X^A(r,s)=m_X(rA)+M_X(s)-m_X(rA\cup E_s).
$$
对于 $r$ 在任一正紧区间内，有连续函数 $0\le f_X(rA)\le1$ 使
$$
             \frac{L_X^A(r,s)}{M_X(s)}
                    =f_X(rA)+O_A(s^{-\delta}),\qquad s\to\infty ,
 \tag{2}
$$
其中常数可依赖该紧区间。这个比值与场单位无关。

在原格 $P\to X$ 上，令 $W$ 为 $PrA$ 内全正事件除以其零场概率，$m=E[\sigma_0 W]$，$\ell$ 为原格的远端磁荷，使 $\ell(\sigma_0)=1$。置
$$
              b_{P,rA}=\ell((\sigma_0-m)W).
$$
它是给定 $PrA$ 全正后的截断二点除以无场二点再将另一端送远的极限。故 $0\le b_{P,rA}\le1$，由 FKG 和 GHS。将 $\sigma_0$ 先投影到一个小的半径 $cP$ 的外壳，投影上确界为 $O(g_P)$，其中 $g_P^2=G(\lfloor P\rfloor e_1)$。因为此壳与 $PrA$ 分离，该替换既不改远端磁荷，也不改与 $PE_s$ 处硬钉权的配对。替换后 $(\sigma_0-m)W$ 的一次范数为 $O(g_P)$。

记 $m_s$ 为只钉 $PE_s$ 的原格根磁化。按有号投影，用外层正记录，内支撑在固定倍 $P$ 的盒内，得
$$
 \begin{aligned}
   E[(\sigma_0-m)W\mid PE_s\text{ 全正}]
                         &=b_{P,rA}m_s+O(g_{Ps}s^{-\eta}),\\
   E[W\mid PE_s\text{ 全正}]&=1+O(g_{Ps}/g_P).
 \end{aligned}
$$
无限外域可取最内侧一层正边界。由正边界一臂 $m_s\asymp g_{Ps}$，首行除以第二行就是再加外域的磁化增量。故格上的损失除以 $m_s$，与 $1-b_{P,rA}$ 之差为 $O_A(s^{-\delta})$。先固定大 $s$ 传递有限几何，再送 $s\to\infty$，得到 $1-b_{P,rA}\to f_X(rA)$ 及 (2)。对 $r$ 的连续性来自固定几何连续性和 (2) 的局部一致性。

## 只用外层的连续变化

由 (1) 断言
$$
                       f_X(rA)=f_X(A)\quad(r>0).
 \tag{3}
$$
这里给出不要求 $\rho_X$ 有密度、也不要求每一小区间有统一下盖的论证。

固定 $0<a<b$，设
$$
     g_{a,b}(v)=\int_a^b k_A(r/v)\,dr,\qquad
     F_{a,b}=\int_a^b f_X(rA)\,dr .
$$
因 $L_X^A(r,s)\to0$，(1)–(2) 给出
$$
           \int_{(S,\infty)}g_{a,b}(v)\,\rho_X(dv)
                         = M_X(S)[F_{a,b}+o(1)] .
 \tag{4}
$$
$g_{a,b}$ 有界，在 $\log v$ 上一致连续，因为将 $v$ 乘 $h$ 后可写成 $h g_{a/h,b/h}(v)$，且 $0\le k_A\le1$。

取 $P_n\to\infty$ 使 $D_{P_n}X\to Z$。由实倍率换元，
$$
    \frac{M_X(P_n u)}{M_X(P_n)}
                \longrightarrow \frac{M_Z(u)}{M_Z(1)}
                               \qquad (u>0).
$$
右端为连续非增函数。故缩放后的测度 $\rho_X(P_n\,du)/M_X(P_n)$ 在每个正紧区间弱收敛到 $\rho_Z(du)/M_Z(1)$。再取子列使 $g_{a,b}(P_n u)$ 对有理 $a,b$ 在所有正紧区间局部一致收敛。两端点的 Lipschitz 界把收敛扩及所有 $a,b$。记极限为 $g^*_{a,b}(u)$。

在 (4) 分别代入 $S=P_n u$ 和 $P_n v$，其中 $0<u<v$。相减后除以 $M_X(P_n)$，取极限得
$$
          \int_{(u,v]}[g^*_{a,b}(x)-F_{a,b}]\,\rho_Z(dx)=0 .
$$
所以 $g^*_{a,b}(x)=F_{a,b}$ 在 $\rho_Z$ 的支撑上处处成立。若 $x,y$ 是支撑内任意两点，取 $h=y/x$，用 $g_{ha,hb}(hv)=h g_{a,b}(v)$ 得
$$
                     F_{ha,hb}=h F_{a,b}.
$$
因为区间任意、$f_X$ 连续，所以 $f_X(hrA)=f_X(rA)$ 对每个 $r>0$ 成立。$M_Z$ 连续，且在无穷远趋零、在一处为正。故 $\rho_Z$ 非零且无原子，支撑不可数。上述所有 $h$ 生成的乘法群稠密，因为对数后的非稠密实加法子群只能离散。再用连续性得 (3)。

## 把有限图样整体送远

用 $\mathcal C_X(A)$ 表[全正硬钉磁荷](../../20261211-ising-kac-fold/extremal/capacity.md#硬钉磁荷)。固定非空 $A$，沿正整数 $n\to\infty$ 平移，得到
$$
        \boxed{\quad
          f_X(A+n e_1)
              =\mathcal C_X(A)^2 K_X(n e_1)[1+O_A(n^{-\epsilon})].
              \quad}
 \tag{5}
$$
$K_X$ 是无场二点。由于 $f_X$ 自身已取过一次远端极限，这里需保留第二端的相对余项。

在格上取 $x$ 为离 $Pn e_1$ 最近的一站，仍以 $W$ 表现在平移图样的归一全正权。由上节的定义，
$$
           1-b_{P,A+n e_1}
               = E[\sigma_0 W]\ell(W)-
                              \ell\big(\sigma_0(W-1)\big).
 \tag{6}
$$
将原点自旋投影到半径 $cPn$ 的外壳，与图样附近半径 $cPn$ 的盒子互离。投影上确界为 $C g_{Pn}$。在图样端对 $W$ 用有号首项，便有
$$
           E[\sigma_0 W]=G(0,x)\ell(W)
               +O_A\big(g_{Pn}^2 n^{-\eta}/g_P\big).
$$
这里固定图样支撑在以 $x$ 为心、半径 $O_A(P)$ 的盒内。主项的配对是原点与 $x$ 的真实格二点。$\ell(W)/u_P\to\mathcal C_X(A)>0$，由硬钉磁荷传递及平移，不受格胞相位影响。

在 (6) 最后一项，只需 $W-1$ 的翻号偶部。将该偶部投影到图样端的 $cPn$ 外壳，由[偶图样融合](../../20261211-tangent-uniqueness/fk/fusion.md)得上确界
$$
                       C_A (g_{Pn}/g_P)^2 n^{-\eta'} .
$$
它与原点投影之积在远端磁荷下替代原来乘积，由两盒条件独立。对这一乘积所需磁荷局部算子范数为 $C/g_{Pn}$，原点投影支付 $C g_{Pn}$，因而 (6) 最后一项仍至多为上述偶融合上盖。送格距极限，利用 $u_P\asymp1/g_P$，便得 (5)。仅有二次比而没有正幂余量不足以确定 (5) 的常数一。

## 切线固定

按 (2) 换倍率有 $f_{D_hX}(A)=f_X(hA)$。故由 (3)，$X$ 和 $D_h X$ 在任一有理图样上都有相同的 $f$。取两组非空有理图样 $A,B$，将其分别平移 $n e_1$，用 (5) 取比，得
$$
       \frac{\mathcal C_X(A)}{\mathcal C_X(B)}
              =\frac{\mathcal C_{D_hX}(A)}{\mathcal C_{D_hX}(B)} .
$$
由[硬钉磁荷比例确定整场](../../20261211-ising-kac-fold/extremal/capacity.md#磁荷的比例确定整场)及参考窗方差一，$D_hX=X$。所需图样只取各自内部同一尺寸即可。平移到远处以后全都避开原点，故使用 (1) 的前提没有越界。

这一步证明了[两半径稿 (7)](transfer.md#结论)所需的单轨道恢复。没有给出其中协方差实际定号。

# 真实升温零场中最低双粒子通道必有概率流失

**同列条件候选，未整链验收。** 从三维精确临界、零场、单位最近邻的自由态选定一条欧氏不变磁切线，按[原模型及单位](input.md)、[实际升温](hot.md)、[正质量 (1)](shell.md)取同一格距列的严格升温零场 $t>0$。记所得实际质量为 $m=m_X(t)$。采用[正吸收和交叉色散](symmetric.md)、[逐阈值以下的角核](pair-angle.md)、[离开阈值的角核](regular-angle.md)及其列出的全部候选输入。不要求临界伸缩、共形、全列唯一或者额外的 Mandelstam 双谱表示。

$W_\pm$ 为两枚最低标量粒子的实际 Haag–Ruelle 入出等距映射。$S=W_+^* W_-$，$v=E_{\rm cm}^2/(4m^2)$，$S_j(v)$ 是对称角空间中偶角动量 $j$ 的乘子。令
$$
             L_j(v)=1-|S_j(v)|^2\ge0 .
$$
则存在无穷多个正偶数 $j$，各自在某个非空实开段上有
$$
        \boxed{\quad
          L_j(v)>0,\qquad
                v\in (1,4)\ \cup\ (8.87,8.90) .
                     \quad}
 \tag{1}
$$
开段依 $j$ 而定，取连续代表。特别存在支在总静心能量严格小于 $2\sqrt{8.90}\,m$ 的波包 $g$，使
$$
         \boxed{\qquad
          \|(1-W_+W_+^*)W_- g\|^2
                    =\|g\|^2-\|Sg\|^2>0 .
                      \qquad}
 \tag{2}
$$
这证明流出的是两枚**最低**粒子的出射子空间。若另有稳定粒子，此结论本身不排除全部损失都进入其它两粒子通道。未由 (2) 声称存在指定的二到四振幅。

## 先排除纯弹性

由[四粒子阈值以下 (1)](pair-angle.md)，在 $(1,4)$ 的每一点附近，充分高的 $S_j$ 一致接近一。由[正对易子和实际角核 (1)](regular-angle.md)，在 $(8.87,8.90)$ 内，除[闭可数的质量组和](mass-threshold.md)对应的点外，也有同一性质。因此[反向平移判据 (1)](opposite.md)的两个常规性假设都已满足。直接得到 $1<v<8.90$ 内的非零损失。为限制出现的位置和分波数，以下给出更定量的版本。

## 振幅平方的实部

沿用[无量纲归一 (1)](symmetric.md)。记 $M_j=\sqrt v(S_j-1)/i$，$I_j=\operatorname{Im}M_j$，则
$$
        2\sqrt v I_j = |M_j|^2 + v L_j,\qquad
         2(\sqrt v-I_j) I_j= \operatorname{Re}(M_j^2)+v L_j .
 \tag{3}
$$
在某点附近若 $S_j\to1$ 本质一致，则高 $j$ 时 $\sqrt v-I_j\ge c>0$。在[角带几何 (1)](arc.md)满足的邻域内，任意非负光滑紧支测试 $\phi$ 有
$$
       \boxed{\quad
        \int\phi(v) I_j(v)\,dv
            \ \le\ C_\phi e^{-2\lambda j}
                   + C\int\phi(v)L_j(v)\,dv
             \qquad(j\text{ 正偶且充分大}).
                   \quad}
 \tag{4}
$$
这里 $\lambda$ 是该几何许可的任意严格内带。陈述只需有[平移色散 (6)–(7)](symmetric.md)及到实际边缘的连接；应用仅在零平移与正平移的两枚圆盘，$t=0$ 的连接与[角带移线证明](arc.md#从色散积分到真实边缘)相同。

证明 (4) 时，不使用纯弹性。由[上缘移线 (3)](arc.md)和该稿[一致有界](arc.md#从几乎处处的边缘恢复一致有界)的部分，在小上半矩形 $F=M_j^{\rm hol}$ 满足
$$
       |F(x+iy)|\le C,\qquad
       |F(x+iy)|\le C e^{-\lambda j}/y ,
$$
且有几乎处处实际边值。故 $F^2$ 的分布上缘就是 $M_j^2$。将 $\phi$ 延到上方，用
$$
            \widetilde\phi(x+iy)
               =\chi(y)\sum_{a=0}^2(iy)^a\phi^{(a)}(x)/a!
$$
其中 $\chi$ 在零附近为一并在矩形顶边前消失。$\bar\partial\widetilde\phi=O_\phi(y^2)$，故 Stokes 公式作用于 $F^2\widetilde\phi$ 时，内部绝对积分至多 $C_\phi e^{-2\lambda j}$。先从 $y=\epsilon$ 算起再送到零即得
$|\int\phi M_j^2|\le C_\phi e^{-2\lambda j}$。在 (3) 的第二式积分给出 (4)。这一估计是实能量平均的翻倍，在振幅平方前没有取模。

## 可定量的择一

定义 $v>1$ 的局部损失带宽
$$
     \Lambda(v)=\sup\left\{\beta\ge0:
        \exists\text{ 包含 }v\text{ 的开段 }J,\
          \sum_{j\ge2,\ j\ {\rm even}}
                  e^{\beta j}\int_J L_j(s)\,ds<\infty\right\} .
$$
这是正数，至少有[原角指数矩](chebyshev.md)给出的严格内带，因为 (3) 使 $L_j\le 2 I_j/\sqrt v$。令 $\nu=3.99$，$\alpha(v)=\operatorname{arcosh}(1+2/(v-1))$。至少以下一项成立。

* 存在 $1<v\le\nu$ 使 $\Lambda(v)<2\alpha(v)$。
* 对[负平移 (2)](opposite.md)所选充分靠近 $-1$ 的**每个** $b>-1$，若 $w=T(v_b)$ 在[闭可数例外](regular-angle.md)外，则
  $$
        \boxed{\quad
          \Lambda(w)\ \le\
              \operatorname{arcosh}(1+2v_b/(w-1)),
          \qquad 8.87<w<8.90 .
                          \quad}
   \tag{5}
  $$

为证此式，设首项不成立。重作[低段扩张](low-arc.md#第一次取零平移)，以 (4) 代替依赖纯弹性的角翻倍。在每个 $1<v\le\nu$，对每个几何所许的 $\lambda<\alpha(v)$，损失项在某邻域内有大于 $2\lambda$ 的指数可积带宽，此处只需小于 $2\alpha(v)$。取 $\phi$ 在更小邻域为一，(4) 使 $I_j$ 在 $2\lambda$ 的任意严格内带可积。由此[实右端 (1)](right-end.md)得到完全相同的每处严格余量，再用该稿同号判据，达到 $|r|<25$。于是 $1<v\le\nu$ 获得吸收带宽至少 $2\alpha(v)$ 的局部可积结论，含任意严格内带。在 $v_b$ 处的[交叉下盖 (2)](low-arc.md)仍成立，因为只用了以零平移取得的圆盘及原小阈差资料。

再作[正平移](low-arc.md#第二次取接近一的正平移)，这一阶段只要求低段严格内带**可积**，所以 $|r|<123$ 仍有效。若存在指定 $w$ 违反 (5)，取该稿末段的 $\lambda$ 略大于 (5) 右端的一半，仍使 $2\lambda<\Lambda(w)$。此处有[非阈值角正则性](regular-angle.md)，故 (4) 可用，$I_j$ 在 $w$ 旁的局部可积带宽严格大于 (5) 的右端，即[相应高点的积分 (3)](opposite.md)。最后用[反向平移的同号多项式](opposite.md#实右端的两个符号)原样推出吸收的上盖与交叉下盖矛盾。这给 (5)，并未在其它高点使用纯弹性。

在上述任一结论给出的点 $v_*$，$\Lambda(v_*)$ 有限。故任取其小开邻域 $J$ 和 $d>\Lambda(v_*)$，有无穷多个正偶 $j$ 满足
$$
                            \int_J L_j(v)\,dv>e^{-dj}.
 \tag{6}
$$
否则取中间指数即可违背定义。选 $J$ 在相应能段且有角算子的连续代表，由[低段 (1)](pair-angle.md)或[非例外段 (1)](regular-angle.md)即可。第二种情形可选到这样的点，因为 $T(v_b)$ 扫过非空开段。这就证明 (1)。取相应单角波包及能量、总动量测试，按两侧等距性得 (2)。

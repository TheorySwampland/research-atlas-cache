# 分离树上按父磁荷作复校准

ising-01 · Lacia。候选。使用[分离几何及原格试验 (1)–(6)](partition.md)、[奇偶消息](../terminal/message.md)、[三标远端式 (1)][vertex]与[扇形反解 (1)–(2)](../audit/inverse.md)。本页只对末层光滑或均匀铺开的代理作复校准。真窗在[耦合稿](coupling.md)中只作实轴校准。

## 目标

取[分离树](partition.md)的任一张有限表，保留 $m_A>0$ 的节点。所有常数均允许依赖 $\delta,L$、球质量常数和模型界，不依赖各权的下界、表数或深度。取 $\epsilon$ 足够小。用
$$
            \Omega=\{0<|z|<3,\quad|\arg z|<\pi/12\}.
$$
对每个节点构造有限支撑站角表 $U_A(z)$，在 $\Omega$ 上全纯，且在零点有单独的全纯奇延拓，延拓半径不要求统一。它满足
$$
       M(U_A(z))\ne0,\qquad J(U_A(z))=z m_A .                        \tag{1}
$$
其每个有效站在上半扇形内剂量虚部严格为正，实轴上剂量从零出发严格递增。对非叶 $A$ 将儿子记为 $D$，作
$$
 \begin{aligned}
     f_A(y)&=J\left(\sum_D U_D(y)\right)/m_A,\\
     U_A(z)&=\sum_D U_D(u_A(z)),\qquad f_A(u_A(z))=z .
 \end{aligned}
$$
这里 $u_A$ 是[扇形反解 (1)](../audit/inverse.md)的自映射。要证的一步估计是
$$
 \boxed{\quad f_A(y)=y+c_A y^3(1+O(\epsilon^2 |y|^2)),\qquad
          c_A\asymp d_A=g_A^2\Big(m_A^2-\sum_D m_D^2\Big)
                         \qquad(y\in\Omega).\quad}                 \tag{2}
$$
若只有一枚儿子则 $c_A=0$，$u_A$ 为恒等。每次合并的配分除各儿子配分积均与一相距不超过 $1/2$，对校准前的全部 $y\in\Omega$ 成立。

## 归一给壁读数

写
$$
       1+E_A(z)+iO_A(z)
               =\mathcal P_A e^{i\sigma(U_A(z))}/M(U_A(z)).
$$
$\sigma(w)=\sum_x w_x\sigma_x$。$E_A$ 为居中偶部，$O_A$ 为奇部，按自旋翻号分解，允许复值。因给壁不改更远的磁系数，$l(O_A(z))=z m_A$。在零点记 $L_A=[z]O_A$，$B_A=[z^2]E_A$。归纳同时维持
$$
 \begin{aligned}
       &\|L_A\|\le C_1 b_A,\qquad \|B_A\|\le C_2 b_A^2,\\
       &\|O_A(z)-z L_A\|\le C_3 |z|^3\epsilon^2 b_A,\qquad
        \|E_A(z)-z^2 B_A\|\le C_4 |z|^4\epsilon^2 b_A^2 .
 \end{aligned}                                                       \tag{3}
$$
这里和下文均用格上上确界。特别是 $l(O_A(z)-zL_A)=0$。正是此等式使每次传递三阶以上的奇误差都能用[投影 (6)](partition.md#原格试验)的小因子，不用沿链可和的三点势。

在末叶 $D$ 的中心小盒内均匀分配总剂量 $U m_D$，记这份站表为 $w_D$，各格站等权。二点上盖给 $E[\sigma(w_D)^2]\lesssim b_D^2$。由零场正窗首根的二阶上盖，$F(w_D)\lesssim b_D$。令 $f_D^0(y)=J(y w_D)/m_D$。单腿正分式在 $|y|\le c/b_D$ 给 $f_D^0(y)=y+O(b_D^2 |y|^3)$，其三次系数与 $b_D^2$ 可比。下盖由[三标远端式 (1)][vertex]对盒中三点的下盖，重标相同用 $-\kappa_4(\sigma_i,\sigma_i,\sigma_j,\sigma_x)=2G(i-j)G(i-x)$，再按 (4) 换单位。该分式亦给三次以后余项 $O(b_D^4 |y|^5)$，故可用[扇形反解 (1)](../audit/inverse.md)令 $U_D(z)=(f_D^0)^{-1}(z) w_D$。

末叶还可在 $|z|\le c'/b_D$ 作圆盘反解。缩小 $c'$，由上述一致近恒等及 Rouché 即得，且与扇形分支相同。给定壁后的自由内图零场首根倒数亦至多为 $C b_D$，全正边界的积分磁化为 $O(b_D)$，因源距壁至少 $c\delta r_D$。由[末叶条件配分的圆盘界](../terminal/message.md#最下面的叶)，归一给壁读数在此小圆盘上一致有界。Cauchy 及奇偶性给 (3)，这里用 $b_D\le C\epsilon$。两种反解均不移动零点处的一次系数。

## 一步合并的相对余项

以下各儿子用同一参数 $y$，暂略参数。置
$$
       P=\prod_D(1+E_D+iO_D),\quad
       k=E_0 P-1,\qquad
       P/(1+k)=1+\sum_D E_D+I^e+i\Big(\sum_D O_D+I^o\Big),
$$
按自旋翻号取两部，$E_0$ 为无条件零场平均。给定各子壁后内部独立，故 $1+k$ 正是相对配分，$\mathcal P_A$ 作用在末式给出父消息。记
$$
               h_A=1-\sum_D p_{AD}^2=\sum_{D\ne D'}p_{AD}p_{AD'} .
$$
固定 $C_1,C_2$ 后再取 $C_3,C_4$，将 $\epsilon$ 取得足够小，使子消息的粗界分别为 $(C_1+1)|y| b_D$ 和 $(C_2+1)|y|^2 b_D^2$。对 $k,I^e,I^o$，令 $k_2,I_2,I_3$ 依次表示其二、二、三次系数。则
$$
 \begin{aligned}
  |k|+\|I^e\| &\le C |y|^2 b_A^2 h_A,\qquad
             \|I^o\|\le C |y|^3 b_A^3 h_A ,\\
  |k-y^2 k_2|+\|I^e-y^2 I_2\|
      &\le C(1+C_3)|y|^4 \epsilon^2 b_A^2 h_A,\\
  \|I^o-y^3 I_3\|
      &\le C(1+C_3+C_4)|y|^5\epsilon^2 b_A^3 h_A .
 \end{aligned}                                                       \tag{4}
$$
$C$ 只用 $C_1,C_2$ 与固定几何。确实去掉单项后的积中每份至少涉及两枚不同的儿子，$b_D\le C_L p_{AD} b_A$，故同阶上盖多 $h_A$。偶项最低为 $-O_D O_{D'}$，奇项最低为 $E_D O_{D'}$ 和三枚奇部的积。$k$ 的单项均为零。除以 $1+k$ 后还要减去由 $k$ 乘单项的贡献。它在奇部从三次起，在偶部从四次起，常数部分的 $-k$ 负责中心化。由 $b_A^2\lesssim\epsilon^2$，所有高两阶的项均有余项所需因子。替换最低阶乘积时逐项用 (3)，偶部的二次项仅用 $C_3$。这给 (4)，且可令 $|k|\le1/2$。

远端磁腿因此满足
$$
             f_A(y)=y+l(I^o)/m_A,\qquad c_A=l(I_3)/m_A .
$$
在包含父邻域的半宽 $2r_A$ 盒上用局部奇泛函界 $|l(V)|\lesssim\|V\|/g_A$，(4) 的末行把五阶误差压到 $C(1+C_3+C_4)|y|^5\epsilon^2 d_A$。还要确认 $c_A$ 正且与 $d_A$ 可比。

令 $w_D^{\rm lin}=[y]U_D(y)$。它非负、支在儿子内部、总剂量 $U m_D$。用 $T(w)=[t^3]J(tw)$。比较 $J(\sum_D U_D(y))-\sum_D J(U_D(y))$ 的三次项，因每枚 $U_D$ 为奇且线性部分相同地出现在两边，得到
$$
      m_A c_A=T\Big(\sum_D w_D^{\rm lin}\Big)-
                                    \sum_D T(w_D^{\rm lin}) .      \tag{5}
$$
右端只留至少跨两枚儿子的三点。其最大范数直径按宏观单位在 $[c_{\delta,L} r_A,4r_A]$ 内。由[三标远端式 (1)][vertex]与重标公式，原格每组有序三点的系数含固定的 $1/6$ 及 $1/U$，余下因子与 $g_A^2/U^2$ 可比。因此 (5) 与
$$
         g_A^2\Big(m_A^3-\sum_D m_D^3\Big)
            \asymp g_A^2 m_A^3 h_A
$$
可比，末步由 $1-p\le1-p^2\le2(1-p)$ 逐项乘 $p$ 相加。这就得到 (2)，特别没有把可能极小的 $h_A$ 丢在误差中。

## 反解后关闭归纳

用 (2) 及[扇形反解 (1)](../audit/inverse.md)，$y=u_A(z)$ 满足
$$
                |y|\le|z|,\quad |y-z|\le C d_A|z|^3 .
$$
反解保上半面及实轴次序。每张有限表又可在零点单独按导数一反解并拼合，奇性逐层保留。线性和二次项为
$$
        L_A=\mathcal P_A\sum_D L_D,\qquad
        B_A=\mathcal P_A\Big(\sum_D B_D+I_2\Big).
$$
以[投影 (6)](partition.md#原格试验)用于各 $L_D$，因 $l(L_D)=m_D$，有
$\|L_A\|\le(C_\delta+C_1/32)b_A$。同理各 $B_D$ 居中，投影总费用至多 $C_2 b_A^2 \sum_D p_{AD}^2/32$，而 $I_2$ 只用 $C_1$ 控制。先后选足够大的 $C_1,C_2$。

对奇部余项，精确写成
$$
       O_A(z)-z L_A
        =\sum_D\mathcal P_A(O_D(y)-y L_D)
                  +\mathcal P_A I^o(y)+(y-z)L_A .
$$
第一项的每个被投影项都有零磁系数，故其和至多为 $C_3|z|^3\epsilon^2 b_A/32$。余项用 (4) 第一行及反解位移，只付 $C|z|^3\epsilon^2 b_A$，常数不含 $C_3,C_4$。对偶部有
$$
       E_A(z)-z^2 B_A
         =\sum_D\mathcal P_A(E_D(y)-y^2 B_D)
           +\mathcal P_A(I^e(y)-y^2 I_2)+(y^2-z^2)B_A .
$$
第一项用偶投影，费用至多 $C_4|z|^4\epsilon^2 b_A^2/32$。余下费用由 (4) 及反解位移控制为 $C(1+C_3)|z|^4\epsilon^2 b_A^2$。依次固定 $C_3,C_4$ 并覆盖末叶，再取 $\epsilon$ 小到满足所有粗界、相对余项和反解门槛。这样 (3) 归纳成立。由子配分与相对配分不为零并用 (1) 的构造，亦得全部节点的无零性及指定荷。没有对任意深度的未归一配分要求统一正下界。

[vertex]: ../../20261211-tangent-uniqueness/rigidity/vertex.md

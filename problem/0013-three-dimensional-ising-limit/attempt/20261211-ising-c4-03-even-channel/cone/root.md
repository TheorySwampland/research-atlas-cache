# 内部角速率在平方根分辨率下的伸缩连续性

ising-max-03，Lacia。题定实际磁切线列 $X_i\to X$。取[带标签的总变差 (1a)](density.md)、[实验室角的外表达](law.md)、[两楔内部表示 (1) 前](radial.md)、08 [应力 (1)–(4)][stress]和相应候选前提。$2ab=k^2+M^2$。记 $J_i=M_i S_i$（静止自旋乘质量），$\mathcal J_i$ 是实验室空间转动的整数生成元。定义
$$
                    r(x)=\operatorname{sgn}(x)\sqrt{|x|} .
$$

## 结论

设 $w_i$ 有界，$w=[w_i]\in P_{\rm int}\mathcal K_c$，且对每个固定 $L$，
$\|\mathbf1_{|J_i|\le L}w_i\|\to_\omega0$。记 $\nu_i$ 为 $w_i$ 对 $r(J_i)$ 的谱测度。则对任意 $h_i\to_\omega0$ 有
$$
    \boxed{\qquad
     \sup_{\|F\|_\infty\le1,\ \operatorname{Lip}F\le1}
       \left|\int\big(F(e^{h_i}x)-F(x)\big)\,d\nu_i(x)\right|
                                          \longrightarrow_\omega0 .
      \qquad}                                                       \tag{1}
$$
这里允许所有频带同时测试。因为支撑向无穷移动，普通的弱收敛连续性不能给出 (1)。等价地，将 $r(J_i)$ 的测度在加法坐标用任意固定正宽度的光滑概率核磨光后，对伸缩有一致的总变差连续模。取紧支光滑核即可，两个次序的差由核在一次范数下的伸缩连续性控制。反向取小宽度使 Lipschitz 误差小。

特别地，设 $D_i\subset\mathbb R$ 是 Borel 集，$D_i^+$ 为其半径一的邻域。若
$$
       \lim_{L\to\infty}\limsup_{i\to\omega}
            \sup_{R\ge L} R^{-1}
                |D_i^+\cap\{R\le |x|\le 2R\}|=0 ,
$$
则
$$
                  \boxed{\qquad \nu_i(D_i)\to_\omega0 .\qquad}       \tag{2}
$$
半径可为任意固定正数。这允许每一大角速率带 $N\le|J|\le2N$ 内有 $o(\sqrt N)$ 枚任意选择的宽 $O(\sqrt N)$ 窗。事实上用 $F(x)=(1-\operatorname{dist}(x,D_i))_+$，在 $0\le h\le d$ 平均 (1)。对固定 $0<d<\log2$，每个 $|x|\ge L$ 的平均上盖为 $C/d$ 乘所给稀疏度。先取超滤极限、再送 $L$ 至无穷、最后送 $d$ 至零。(1) 在这一顺序的统一误差由选违反列得到。

## 实验室角作标签

若 $v=[v_i]\in P\mathcal T_n$、$b>0$，则 $b^0=b$。考虑实函数列 $\psi_{i,l}(m)$，$m\in\mathbb Z$，$l$ 为任意可数标签。设
$$
      \sum_l|\psi_{i,l}(m)|^2=1,\qquad
      \sup_m\sum_l|\psi_{i,l}(m+1)-\psi_{i,l}(m)|^2\to_\omega0 .
$$
则
$$
       \widetilde v_i=(\psi_{i,l}(\mathcal J_i)v_i)_l
       \quad\text{满足}\quad b^0=b>0 \text{ 于 }[\widetilde v_i] .
                                                                    \tag{3}
$$
$[\widetilde v_i]$ 用[带标签稿](density.md)的定义，不要求提升后仍在原两楔共同支撑中。

先取固定物理能量上盖的代表，记加标签的等距为 $C_i$。对 $b$、其有界连续函数及任一固定窗的压缩零面应力 $R_N(\gamma)$，有
$$
            \|(T_i\otimes1)C_i-C_i T_i\|\to_\omega0 .
$$
因对转动共轭下有共同算子范数连续模的算子，先作固定阶 Fejér 平均即可。每个频移 $j$ 的误差至多为算子上盖乘 $\sup_m\|\psi_i(m+j)-\psi_i(m)\|_{\ell^2}$，由输入输出角的正交性。$b$ 用平移动量的线性变换，固定零面窗在固定物理能带内用应力张量旋转及点型上盖，点的位移用有界能带平移生成元比较。此处常数允许随每个固定 $N$ 增长，只在列极限后才送 $N$。故两份总量和局域纵荷的期望在加标签前后相同，正性给 (3)。若能量仅谱紧，先用物理能量连续截断，因其与 $\mathcal J_i$ 强对易且 $b^0$ 与平移强对易，取闭包即可。

## 实验室角与内部频率的联合逼近

取固定 $0<\eta<1$。选实 Schwartz 函数 $\chi$，Fourier 支撑在 $(-\pi,\pi)$，使 $\sum_l|\chi(x-l)|^2=1$，$l\in\mathbb Z$。可取任一满足支撑的实函数再按二次范数归一，由 Fourier 级数 Parseval 即得。先测量
$$
      L_l=\chi\big(r(\sqrt2\mathcal J_i)/\eta-l\big),\qquad
      T_l=\chi\big(r(J_i/b)/\eta-l\big).
$$
第一份标签要在小角处修正才满足 (3)。先证对 $v_i=\varphi\otimes w_i$ 的估计。取范数一光滑外波支在 $1<b<2,\ |k|\le d\le1$，$d$ 可任意小且固定。则
$$
       \boxed{\qquad
       \limsup_{i\to\omega}
         \left(\sum_l\|(L_l-T_l)v_i\|^2\right)^{1/2}
                    \le C d\,\eta^{-2}\sup_i\|w_i\| .
        \qquad}                                                     \tag{4}
$$
常数不含 $\varphi$ 的导数。这里先送 $i$，最后才缩 $d$。若不缩横动量，只由常规一阶误差可达比平方根更宽的分辨率。

确实先按质量取一固定上盖。逐联合谱值 $j=MS,\ R=|j|\to\infty$，同[相位稿 (5)](phase.md)取
$$
      L=\sqrt2\mathcal J_i/R,\qquad
      L_0=\operatorname{sgn}(j)/b,\qquad L-L_0=\sqrt2 i\partial_\phi/R .
$$
取固定光滑紧支实 $q$ 在 $1/2\le|x|\le1$ 的邻域等于 $r(x)$。以更小平顶窗限制在此邻域内，误差在 $\varphi$ 上为 $O_{\varphi,M_{\max}}(R^{-1})$，因为固定平顶窗在 $L,L_0$ 上的差可按 Fourier 积分一次比较。于是可比较
$$
   e^{it\sqrt R q(L)/\eta}\varphi \quad\text{与}\quad
   e^{it\sqrt R q(L_0)/\eta}\varphi,\qquad |t|\le\pi .
$$
先用 $q$ 的 Fourier 演算，在 $\psi=e^{iuq(L_0)}\varphi$ 上有
$$
     \|(q(L)-q(L_0))\psi\|
             \le R^{-1}(C_{\varphi,M_{\max}}+C d\,|u|).
$$
这里 $\partial_\phi b=k/\sqrt2$，打到相位的一项有 $|k|\le d$，不含质量上盖；打到原 $\varphi$ 才用其导数。再在 $|u|\le\pi\sqrt R/\eta$ 上作 Duhamel 比较，费用为
$O_{\varphi,M_{\max}}(1/(\eta\sqrt R))+C d/\eta^2$。按 $\chi$ 的 Fourier 级数 Parseval，全部标签误差平方和即上述酉之差模方对 $|\widehat\chi|^2$ 的归一积分。对 $w_i$ 按谱积分，先撤固定 $|J|$ 低带，再撤质量上盖，得 (4)。

在这些波上，实验室角的每个固定低段也趋零，直接用上段平顶窗或[离散角律 (1)](law.md)。因此可选 $K_i\to_\omega\infty$ 充分慢，使 $|\mathcal J_i|\le2K_i$ 的范数仍趋零。把 $r(\sqrt2 m)$ 在 $|m|<K_i$ 内改为两端点之间的线性插值，得到 $\widetilde L_l$。由于 $\sum_l|\chi'(x-l)|^2$ 一致有界，修正后的相邻标签差的 $\ell^2$ 范数为 $O_\eta(K_i^{-1/2})$。修正只花 $o(1)$ 范数，故 (3) 适用，(4) 不变。

## 读回伸缩

加标签后的纵频测度 $\widetilde\nu_{i,l}$ 是 $\widetilde L_l v_i$ 的 $b$ 分布。由 (3) 和带标签稿 (1a)，在所有标签同时作 $b\mapsto e^{2h_i}b$ 所得总变差之和趋零。用 $F(\eta l\sqrt b)$ 作标签与 $b$ 的联合有界测试。按 (4) 换成 $T_l$，两次期望误差至多 $C d/\eta^2$，常数含原范数上盖。$T_l$ 在 $b,J_i$ 联合谱上就是普通乘子，且
$$
       \sum_l|\chi(x-l)|^2|x-l|\le C_\chi .
$$
故在 $1<b<2$，将 $\eta l\sqrt b$ 换成 $r(J_i)$ 的期望误差至多 $C\eta$，伸缩后同理。外波范数一，最后得到 (1) 左边的上极限至多 $C(d/\eta^2+\eta)$。先以 $d=\eta^3$ 选每份外波，送列极限后送 $\eta$ 至零即得 (1)。

**范围。** 这里只读内部角速率的边际。平移连续模没有对内部质量的每个条件纤维作断言。特别 $M^2$ 与 $M_0^2=2ba_0-k^2$ 在局域作用上要区分，未以反轴的一阶矩导数当成真实质量的对易。

[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md

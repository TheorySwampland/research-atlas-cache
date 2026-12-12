# 两条尺度协变切线的归一割线

下文使用共形端的[局部范数](../../../20261211-conformal-locality/choice/drift/secant/norm.md)、[加强定义](../../../20261211-conformal-locality/choice/drift/secant/extension.md)及相关工作稿。
这里列出两边都已是共形切线时的用法。
谱分裂公式只用下文的局部插入，最后的非零性用于推出共同核条件。

## 规范及观测

固定一条有尺度律的实际磁切线 $X$。
设同类切线 $Y_j\to X$，每个 $Y_j$ 都不同于 $X$，用同一对分离磁窗的乘积期望为一定标。
伸缩维数依次记为 $\Delta,\Delta_j$，置 $\beta=3/2-\Delta$。
采用共形端[两条切线的割线 (1)–(2)](../../../20261211-conformal-locality/choice/drift/secant/curve.md)给出的窗口与加强范数 $d=d_j$。
定义范数时将第一模型取为 $Y_j$，第二模型取为 $X$，共同参考指数就是 $\Delta$。
下文单元和磁矩差都取相反方向 $X-Y_j$。
范数定义对两模型的对数差只取绝对值，允许输入类也不指定真输入来自哪一边，所以交换方向不改上盖。
由该稿
$$
   0<d\to0,\qquad |\Delta_j-\Delta|\le d .
$$
由[整盒观测 (1)](../../../20261211-conformal-locality/choice/drift/secant/observe.md)，只要 $d^{1/100}\le u\le1$，任一固定有界域上用强度 $u^{-\beta}$ 或其固定有界倍数读两边，得到
$$
 \operatorname{Hell}+\operatorname{TV}\le C d\,u^{-3}p(u),
             \qquad p(u)=(1+|\log u|)^{32}.                         \tag{1}
$$
较大固定倍数用该稿 $a=1/50$，再按需要逐点减弱读出。
把固定域上任一份信号再乘确定系数 $1+O(d)$，(1) 不变。
为此把域分成 $O(u^{-3})$ 个观测盒，逐盒沿系数插值。
单盒对数密度导数在本模型真输入下有一致二阶矩，由[局部乘法微分](../../../20261211-conformal-locality/stress/local.md)，每盒只付 $O(d)$ 的 Hellinger 距离。
系数可在盒内有界可测，因为乘法微分在报告核的每槽直接乘有界函数，不对系数取导数。
局部矩证明用[小盒稿](../../../20261211-conformal-locality/field/density.md)的条件密度，在本单位内所有强度和场的规范都在固定正紧区间。

## 极限插入

取观测长度 $u$，在整空间信号系数 $b_u=u^{-\beta}$ 下，以边长 $u$ 的格给所有格独立连续顺序。
用真报告 $W+b_u X$ 逐格替换独立纯噪。
以 $z$ 为格心，用该格替换时两模型对数密度差的增量，除 $d$，按纯噪和顺序平均，在真输入下中心化，记为 $J^j_{u,z}$。
无穷域增量和局部截断采用[单元稿](../../../20261211-conformal-locality/choice/drift/secant/action.md)。
对权 $H$ 和真报告读数 $F$，记
$$
 L^j_u(H,F)=u^{-3}\int H(z) E_X[J^j_{u,z} F]\,d^3z .                \tag{2}
$$
弱报告读数可由强报告再加独立噪声得到，在 (2) 中按相同强报告耦合。
若 $F$ 只读原场，则仪器噪声可在 $J^j$ 上先积分。
格相位已均匀平均，故 (2) 中有 $u^{-3}$。

固定二幂 $u$，沿共同子列取单元弱极限，再使 $u\downarrow0$。
由[单元稿 (5)–(8)](../../../20261211-conformal-locality/choice/drift/secant/action.md)，存在
$$
             v\in M_X,\qquad
 \lim_{u\downarrow0}\lim_j L^j_u(H,G)=\langle O_v(H)G\rangle         \tag{3}
$$
对任意光滑紧支 $H$ 与距其正远的有界原场读数 $G$ 成立。
此处 $M_X$ 为自旋翻号偶、$O(3)$ 标量的维数三初级空间。
极限中的点插入采用球面条件代表，伸缩维数恰为三。
原场始终为 $X$，故所有固定域上的弱极限均可在同一概率空间中读取。

## 非零性及符号

沿共同子列可将 $v$ 取成非零。
确实[两条切线的割线 (2)](../../../20261211-conformal-locality/choice/drift/secant/curve.md)给出至少一个分离磁矩的归一差极限非零。
采用本页单元，即先取 $X$ 为真输入时，[磁腿接触公式 (1)](../../../20261211-conformal-locality/choice/drift/secant/tangent.md)给出
$$
  \lim_j\frac{E\prod_k X(f_k)-E\prod_k Y_j(f_k)}{d_j}
                  = B_v^{\rm ren}(\mathbf f)
$$
对每一组分离磁窗成立，故 $v\ne0$。
报告系数在交换后仍用 $\Delta$，第二模型的维数与之相差至多 $d$。
在两模型均无格相位时，这几份证明中所需的共同指数只用于 [观测几何 (2)](../../../20261211-conformal-locality/choice/drift/secant/geometry.md)、正交合并及固定单位的归一极限。
各自尺度律、全窗口上的一致振幅比和相同读出系数均保证这些用法。
也可直接在固定 $u$ 交换单元真输入，先截到固定局部域，按两边的 Hellinger 收敛与除 $d$ 后共同四次矩上盖换测度，再送截断半径趋于无穷。
因此该 $v$ 就是原顺序极限插入的相反数。

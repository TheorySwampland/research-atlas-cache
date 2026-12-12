# 用实源的交叉比控制有号过零数

采用 01 端[两块表示 (1)][block]及[有号惯性公式 (4)–(5)][cross]、本端[酉块 (1)–(3)][scatter]的候选输入。记 $Z(f)=E e^{X(f)}$，$M(f)=Z(if)$，$k(f)$ 为[有号过零数 (2)][phase]。$X$ 是题定三维最近邻、单位耦合、精确临界、零场、无限自由态的任一实际磁切线。本页的算子部分也适用于有限铁磁图与原格有限站表。$f,g$ 为两枚非负有界紧支体窗，可重叠，不需分离或同形。

## 结论

记两份实场的交叉比对数及其剂量积分为
$$
 \begin{aligned}
   D(f,g)&=\log\frac{Z(f+g)}{Z(f-g)},\\
   B(f,g)&=D(f,g)+\int_0^1[D(f,tg)+D(tf,g)]\,\frac{dt}t,\\
   P(f,g)&=\log Z(f)+\log Z(g).
 \end{aligned}
$$
以上均非负，原点附近积分收敛。对 $\sigma\in\{1,-1\}$，$0<\epsilon\le1/2$，有绝对常数 $C$ 使
$$
 \boxed{\begin{aligned}
     k(f+\sigma g)&\le k(f/(1-\epsilon))
             +\sigma k(g/(1-\sigma\epsilon))+C B(f,g)/\epsilon^2,\\
     k(f+\sigma g)&\ge k(f/(1+\epsilon))
             +\sigma k(g/(1+\sigma\epsilon))-C B(f,g)/\epsilon^2 .
 \end{aligned}}                                                       \tag{1}
$$
只在所用读数都非根时断言。还有对任意固定 $T_*>0$，
$$
 \boxed{\quad
   \int_0^{T_*}\big|k(s(f+\sigma g))-k(sf)-\sigma k(sg)\big|\,ds
      \le C_{T_*}\left[B(f,g)+\sqrt{P(f,g) B(f,g)}\right] .
       \quad}                                                        \tag{2}
$$
振幅积分不要求有号方向沿振幅单调。离散的碰根值可忽略。

由实场 FKG 及 [Ding–Song–Sun 的任意背景协方差上盖][surface]，$D(f,tg)\le 2t\,E[X(f)X(g)]$。也可直接对 $z,w$ 在矩形 $[0,1]\times[-t,t]$ 上积分 $\partial_z\partial_w\log Z(z f+w g)$。因此 $B$ 至多是交叉二点的固定倍数。下文的实用处是许多紧邻的强源对上 $B$ 小得多。[面积上盖 (1)–(4)][area]把边长 $L$ 的相邻两团费用降至 $B\lesssim L^2$，而交叉二点可超过体积阶。

## 两块酉的距离

按[两块表示][block]写自伴矩阵 $T$，独立版本 $T^0$ 将非对角两块置零。对任意自伴矩阵 $H$ 写 $U_H=(I-iH)(I+iH)^{-1}$，令 $U=U_T,\ U^0=U_{T^0}$。由[酉块 (1)][scatter]，
$$
    \|U_{12}\|_2^2=\|U_{21}\|_2^2\le 2D(f,g).
$$
此处和以下在范数下标 $1,2$ 分别指迹范数与 Hilbert–Schmidt 范数。沿第二剂量 $t$ 从零加到一，[酉块 (3) 的导数][scatter]给
$$
        \partial_{\log t}U_{11}=\tfrac12 U_{12} U_{21}.
$$
导数中的两块均按当前剂量。因此
$$
    \boxed{\qquad
       \sum_{j=1,2}\|U_{jj}-U^0_{jj}\|_1\le B-D,\qquad
       \|U-U^0\|_2^2\le 4B .
            \qquad}                                                 \tag{3}
$$
第二式的对角差各自用算子范数至多二乘迹范数。该估计完全不需要 $D$ 很小。

为避免无穷维角的迹问题，以下先用[两块稿的有限多项式逼近][block]。$T,T^0$ 均取其有限版，非零谱正负配对，$D,B,P$ 用相应多项式在纯虚角的值代替。固定测试后，逼近充分晚时在本文全部实剂量紧段内分子和分母均为正，仍可用同一行列式比和导数。两条被积曲线从零起步，导数一致有界，故 $B$ 也收敛。最后传递方法见末节。

## 单位圆的割线

对任意可逆自伴有限矩阵 $A$，要求 $A-T$ 可逆。取 $\arg$ 在 $(0,2\pi)$ 的分支。则
$$
   2\pi[n_-(A-T)-n_-(A)]
      =\operatorname{Tr}\big[\arg(U_A^* U_T)-\arg U_A^*\big]
                                      +2\operatorname{Tr}\arctan T . \tag{4}
$$
$n_-$ 只计严格负特征值。事实上 $U_A^*U_T$ 无特征值一，因 $U_T-U_A=2i(I+iA)^{-1}(A-T)(I+iT)^{-1}$。固定 $A$ 后，右边对 $T$ 连续且由行列式总为 $2\pi$ 的整数倍。指定 $A-T$ 的惯性所得集合连通，可先将本征值保持符号移到正负一，再酉共轭。故只需验 $A,T$ 同时对角化的情形。对单个实数 $a,t$，未取支的角为 $2\arctan a-2\arctan t$，取支时恰在 $t>a$ 时加 $2\pi$，给 (4)。

令 $S=\operatorname{diag}(I,\sigma I),\ A=S/s$，
$$
          W_s=U_A^* U,\quad W_s^0=U_A^* U^0,\quad
               \alpha(s)=2\arctan(1/s).
$$
于是 $U_A^*=\operatorname{diag}(e^{i\alpha(s)},e^{i\sigma\alpha(s)})$。由[有号惯性公式][cross]，$k(s(f+\sigma g))=n_-(A-T)-n_-(A)$。独立版恰给 $k(sf)+\sigma k(sg)$。在两个读数相减时，两枚 $\operatorname{Tr}\arctan$ 都因对称谱为零。故所求差 $\Delta k_s$ 有
$$
  2\pi \Delta k_s=\operatorname{Tr}[\arg W_s-\arg W_s^0].
$$
固定独立两块各自的正交特征基 $v_j$，同时是 $W_s^0$ 的特征基，特征角记为 $\beta_j(s)$。另取 $W_s$ 的正交特征基 $u_i(s)$ 及特征角 $\gamma_i(s)$。去掉下标 $s$，置
$$
      c_{ij}=|\langle u_i,v_j\rangle|^2,\qquad
             b_j=\|(U-U^0)v_j\| .
$$
则
$$
 \begin{aligned}
       2\pi\Delta k_s
          &=\sum_{ij} c_{ij}(\gamma_i-\beta_j),\\
       \sum_i c_{ij}|e^{i\gamma_i}-e^{i\beta_j}|^2&=b_j^2,\qquad
                                      \sum_j b_j^2\le4 B,\\
       \left|\sum_{ij}c_{ij}\sin(\gamma_i-\beta_j)\right|
          &=\left|\Im\operatorname{Tr}
                    [(U-U^0)(U^0)^*]\right|\le B .
 \end{aligned}                                                       \tag{5}
$$
最后一行用 (3)，非对角块不入迹。它在有号情形避免为所有远离割线的角支付一次幂绝对值。

## 固定端点

取 $s=1$。对 $0<\eta\le1/4$，$0<\beta,\gamma<2\pi$ 有
$$
    (\gamma-\beta)-\sin(\gamma-\beta)
          \le 2\pi\mathbf1_{\{\beta<\eta\}}
                     +C\eta^{-2}|e^{i\gamma}-e^{i\beta}|^2 .
$$
事实上差在 $[-2\pi,0]$ 时左侧非正，在 $[0,\pi]$ 时二次上盖足够，在 $(\pi,2\pi)$ 且 $\beta\ge\eta$ 时弦长至少为 $c\eta$。负号版将两角反射到 $2\pi-\beta,2\pi-\gamma$。按 (5) 及 $\sum_i c_{ij}=1$，上盖只需另付 $\beta_j<\eta$ 的条数，下盖只需另付 $\beta_j>2\pi-\eta$ 的条数。

取 $\eta=\epsilon/3$。对正号块，$\beta_j$ 是 $\pi/2-2\arctan\lambda_j$ 取支，$\lambda_j$ 为对应自伴块的特征值。$\beta_j<\eta$ 必有 $1-\epsilon<\lambda_j<1$，$\beta_j>2\pi-\eta$ 必有 $1<\lambda_j<1+\epsilon$，由 $2/(1+x^2)$ 在 $[1/2,3/2]$ 的下界即可。负号块反射角并以 $-\lambda_j$ 为正特征值读数，两个区间交换。与原独立项合并即得 (1)。若独立原端恰在根上，可将两窗同时乘趋于一的正倍数，保持 (1) 中所有实际使用的非根读数。

## 积分后

将上节的标量估计改为
$$
    |(\gamma-\beta)-\sin(\gamma-\beta)|
          \le C\min\!\left(1,\
            \frac{|e^{i\gamma}-e^{i\beta}|^2}{d(\beta)^2}\right),
        \quad d(\beta)=\min(\beta,2\pi-\beta,1).
$$
对 $i$ 加权求和，右侧至多 $C\min(1,b_j^2/d(\beta_j(s))^2)$。每个独立角的连续提升在 $0<s\le T_*$ 走过长度至多 $\pi$ 的区间，速度绝对值 $2/(1+s^2)$。因此
$$
        \int_0^{T_*}\min(1,b_j^2/d(\beta_j(s))^2)\,ds
                      \le C_{T_*}\min(1,b_j).
$$
若独立自伴特征值模小于 $1/(2T_*)$，全段到割线都有固定正距离，积分可换成 $C_{T_*} b_j^2$。其余特征值数至多 $C_{T_*}P$，因为每对正负特征值在独立两块 $\log Z$ 的和中贡献 $\log(1+\lambda^2)$。于是用 Cauchy、(5) 即得 (2)。

最后在逼近列上传递。对固定非根向量，由[有号惯性公式][cross]的上侧对数分支，有限多项式的读数最终等于目标整数。这也可将两角从同一正虚部出发走到实端点，最后在无零小邻域下降，整函数紧开收敛保持对数支。对 (2) 沿射线只去掉离散的根，用 Fatou。传至有界紧支非负体窗时，先以非负光滑窗按共同紧支及共同上盖逼近，再同法取极限，或直接用格胞。各次的 $D,B,P$ 连同原点一阶导数均由指数矩传递。此处只用同一条场律内部的压力和相位，不预设跨格宽的序。

[block]: ../../../20261211-c4-01-dilation-order/audit/block.md
[cross]: ../../../20261211-c4-01-dilation-order/rank/cross.md
[phase]: ../../../20261211-scale-rigidity/zero/phase.md
[scatter]: ../sector/scatter.md
[surface]: ../../core/surface.md
[area]: area.md

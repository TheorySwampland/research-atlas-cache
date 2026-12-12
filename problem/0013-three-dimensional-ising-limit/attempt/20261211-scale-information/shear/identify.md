# 两位置压强差的比值同时识别两份径向谱

ising-04，Lacia。接[平移竖键 (1)–(2)](translate.md)、[径向谱 (1)–(3)](radial.md)、[单层单位 (1)–(2)](../band/native.md) 和所引候选输入。全篇只用 $D=\operatorname{diag}(T,T,T^{-2})$。

## 分开读取

取一对固定磁切线 $X,Y$，各按 $F'(1)=1$ 定单位。取固定 $h_0\ne0$，用 $\nu_h=(\delta_0+\delta_h)/2$，记
$$
       R_{X,Y}(T,h)=\frac{\Pi_D-\Pi_{\nu_h,D}}
                            {\Pi_D-\Pi_{\nu_{h_0},D}} .
$$
分母对充分大的 $T$ 为正，因任意趋于无穷的序列都有[平移稿 (2)](translate.md)所述的子列，右侧严格正。在该版的子列上，取 $K_Z(1)=1$，有
$$
       R_{X,Y}(T,h)\longrightarrow
               \frac{A(0)-A(h)}{A(0)-A(h_0)} .                     \tag{1}
$$
所以只用有理平移上同一列的读数极限即可恢复 $K_Z$ 及 $C_Y$ 的正常数倍类。这里 $C_Y$ 是真实正恒源一的截断二点。若改为读 $(\Pi_D-\Pi_{\nu_h,D})/\epsilon_T$，则恢复两者的绝对值。

证明。$A$ 连续，在无穷远趋零，故两份 (1) 右端相同就有 $A_1=c A_2$，$c>0$。由[径向谱 (3)](radial.md)和正频率上的连续性，
$$
        \widehat K_{Z_1}(r)\widehat C_{Y_1}(s)
              =c\,\widehat K_{Z_2}(r)\widehat C_{Y_2}(s)
                         \qquad(0<r\le s).
$$
这里 $r=|k_\perp|,\ s=|k|$，可自由取遍所列三角区域。取任意两份 $r$ 并用同一足够大的 $s$，由全正性得第一对谱成比例。于是第二对谱也成比例。两份谱没有额外原点质量，故可逐一反演。$K_Z(1)=1$ 固定第一份比例；若给出绝对读数，第二份也随之固定。

## 所有单场读数相同时的刚性

令 $\mathcal X$ 是全部实际磁切线经 $F'_X(1)=1$ 归一后的族。取**同一场的两份独立副本**。下列两个断言等价。

* 对每个有理三维平移 $h$，$\lim_{T\to\infty}R_{X,X}(T,h)$ 存在，对所有 $X\in\mathcal X$ 相同。
* 存在共同的 $\alpha\le\Delta\le\beta$ 和单一径向函数 $C_*$，使每个 $X\in\mathcal X$ 都满足
$$
 \boxed{\begin{aligned}
      C_{X,H}(x)&=H^{2\Delta/(3-\Delta)}
                          C_*(H^{1/(3-\Delta)}x) &&(H>0),\\
      K_X(x)&=c_* |x|^{-2\Delta} &&(x\ne0),\\
      F_X(H)&=\frac{3-\Delta}{3}|H|^{3/(3-\Delta)} &&(H\in\mathbb R),
           \qquad
      \int C_*=\frac{\Delta}{3-\Delta}.
 \end{aligned}}                                                     \tag{2}
$$
这里 $C_{X,H}$ 是单层常源 $H$ 的截断二点，$c_*>0$ 对全族相同。$\alpha,\beta$ 是共同滑动幂。没有从 (2) 直接推断高阶矩相同。

由 (1)，第一条使全部 $C_{X,1}$ 成比例。事实上下述证明只需要这一比例。固定一个 $X$，对 $s>0$ 取
$$
        s^3 H_s F'_X(H_s)=1,\qquad n_s=F'_X(H_s),\qquad
                          X_s=X(s\,\cdot)/n_s .
$$
$X_s\in\mathcal X$。每份 $C_{X_s,1}=c(s)C_{X,1}$，于是
$$
      C_{X,H_s}(sx)=b(s) C_{X,1}(x),\qquad b(s)=n_s^2 c(s).
                                                                    \tag{3}
$$
$0\le K_X-C_{X,H}\le F'_X(H)^2$ 由 GKS 和 GHS。让 $x\to0$ 先保持 $s$ 固定，得 $K_X(sx)/K_X(x)\to b(s)$。故 $b$ 是乘法函数，由滑动幂局部有界，必为 $s^{-2\Delta}$，$\alpha\le\Delta\le\beta$。各 $X$ 的 $C_{X,1}$ 成比例，故所有这样的 $\Delta$ 相同。

在 (3) 中以 $x/s$ 代入，再让 $s\to\infty$。因 $n_s\asymp g_X(s)\to0$，得到
$$
                       K_X(x)=\lim_{s\to\infty}
                                     s^{-2\Delta} C_{X,1}(x/s).
$$
存在这个极限已使 $K_X$ 在全正轴精确齐次。

## 消去剩余常数

令 $\chi=\int C_{X,1}>0$。由[正源截断二点 (1)](../band/periodic.md)和正轴压强的局部全纯性，
$F''_X(H)=\int C_{X,H}$。于是 (3) 给
$$
     F''_X(H_s)=\chi s^{3-2\Delta},\qquad
                  \frac{H_s F''_X(H_s)}{n_s}=\frac{\chi}{s^{2\Delta}n_s^2}.
$$
置 $u=s^{2\Delta}n_s^2$。对定义式作对数微分得
$$
        \frac{du}{d\log s}
                    =2u\left(\Delta-\frac{3\chi}{u+\chi}\right).
                                                                    \tag{4}
$$
由于 $n_s\asymp g_X(s)$ 且刚证得精确齐次，$u$ 在整个正轴被两个正常数夹住。右侧括号严格递增，故若 $u$ 高于唯一正平衡值则向前无界，低于它则向前趋零。两者都不可能。由 $u(1)=1$，平衡值为一，即 $\chi=\Delta/(3-\Delta)$，$n_s=s^{-\Delta}$，$H_s=s^{-(3-\Delta)}$。这给 (2) 的常场指数与系数。所有 $C_{X,1}$ 的积分相同，故原来所差的比例也是一。再由短距式知 $c_*$ 相同。这证明第一条推出第二条。反向把 (2) 代入 (1)，每一收敛子列上的 $K_Z$ 与 $C_Y$ 都已固定，即得。

**状态。** (1) 是双层辅助压强的识别结果。第一条的收敛与场间一致性尚未证明。即使有 (2)，仍要解决非均匀背景或更高联合读数的确定问题。

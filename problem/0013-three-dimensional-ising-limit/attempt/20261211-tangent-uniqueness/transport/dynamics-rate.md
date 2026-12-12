# 一侧压强缺口控制有限网格的全部高斯窗矩

用[单掩码稿 (9)](dynamics-current.md)的 $D_B(R,k)$，即用
$$
 B_Z(h)=2\log E e^{Z(h)}-E_h Z(h),\qquad
          P_Z(h)=\log E e^{Z(h)} .
$$
源是正整数乘一枚粗胞合集指示，同一物理源分别施加到 $X=X_R,Y=X_{kR}$。增长盒边长记为 $L_R$。仍是高斯参考窗 $\psi(x)=e^{-|x|^2}$ 的格胞方差一规范。写 $\Delta$ 为第一份减第二份，令
$$
                \epsilon=\max\{D_B(R,k),R^{-1},L_R^{-1}\}.
$$
$k$ 为任意正整数。令 $\mathcal G$ 为 $\psi_z=\psi(\cdot-z)$、$|z|\le1$ 的非负有限线性组合，要求系数和至多一。存在与 $k$ 无关的常数使
$$
 \begin{aligned}
       \sup_{f\in\mathcal G}|\Delta P(f)|&\le C\epsilon^{1/40},\\
       \sup_{|z_i|\le1}
           \left| E\prod_{i=1}^m X(\psi_{z_i})
                   -E\prod_{i=1}^m Y(\psi_{z_i})\right|
                                     &\le C_m\epsilon^{1/80}.       \tag{1}
 \end{aligned}
$$
只用 (9) 中 $n\le C\epsilon^{-1/8}$ 的测试。更确切地，如用一个上限 $N$ 截断 (9)，将 $N^{-8}$ 乘充分大的常数再放入 $\epsilon$ 即可。也可取两个误差方向中较小的一个。以上估计没有给出 $D_B$ 自身的趋零速率。

## 从单掩码到连续源

记 $\mathcal F$ 为 $\mathcal G$ 再加上
$$
        (\psi\pm s\psi_z)_+,\qquad 0\le s\le1,\quad |z|\le2 .
$$
这些源都非负，有一致的高斯尾和一阶弱导数的高斯上盖。对 $0<t\le\epsilon^{-1/8}$ 有
$$
      [\Delta B(tf)]_+\le C(1+t)^2\epsilon^{1/10}
                                             \qquad(f\in\mathcal F).\tag{2}
$$
只需证明 $\epsilon$ 充分小的情形。下面的二点、GHS 及全正臂输入与[预测稿](dynamics-variance.md)相同。

先以 $p=C_0\sqrt{\log(1/\epsilon)}$ 为半宽，在完整粗胞组成的盒内保留 $f$ 并替换为每个粗胞的平均，外面置零，得 $f_R$。有 $\|f_R-f\|_1\le C\epsilon$。在两网格上 $B_Z(tf)$ 的变化都至多 $Ct^2\epsilon$。确实[单掩码稿 (8)](dynamics-current.md)给出 $0\le\nabla B_Z(h)\le m_Z^h\le K_Z h$，线段上的 $h$ 有共同的 $Ct$ 倍高斯上盖，故右侧一致至多 $Ct$。

**复制。** 取 $s_0=\epsilon^{-1/4}$，对该小盒内任一粗胞合集 $A$，有
$$
        \Delta B(n\mathbf1_A)
                 \le Cn^2\big(s_0^3D_B(R,k)+p^3 s_0^{-\alpha}\big) . \tag{3}
$$
在增长盒内以间距至少 $s_0$ 放置至少 $c V_R/s_0^3$ 枚副本，均以粗格平移，$p\ll s_0\ll L_R$。在一枚副本内加上其它副本的源时，磁化变化在强度从零到 $n$ 的整段内至多 $C s_0^{-\alpha}$，见[局部化 (6)](dynamics-variance.md)。故压力和 $E_h Z(h)$ 各花每盒至多 $Cn p^3 s_0^{-\alpha}$。再对并集用 (9)，即得 (3)。

**独立抽胞。** 取 $n=\max(1,\lceil t\|f_R\|_\infty\rceil)$，在每个粗胞 $i$ 独立按概率 $t f_R(i)/n$ 放进 $A$。记
$$
 U_Z(\lambda)=E_A P_Z(\lambda n\mathbf1_A),\qquad
 W_Z(\lambda)=P_Z(\lambda t f_R),\qquad 0\le\lambda\le2 .
$$
则
$$
           0\le U_Z-W_Z\le Cn^2 p^3 R^{-3+2b} .                   \tag{4}
$$
逐个将抽取变量替成均值。每次的线性项消去，二阶导数由 GHS 上盖为 $4n^2 K_Z[\mathbf1_i,\mathbf1_i]\le Cn^2 R^{-6+2b}$。这是对一枚粗胞的实际双积分，对细层也成立。共有 $O(p^3R^3)$ 枚粗胞。凸性给非负性。

两函数关于 $\lambda$ 的二阶导数都至多 $Cn^2p^6$，用 $p\ge1$ 和零场二点包络即可。按步长 $R^{-3/2+b}$ 作差商，(4) 给
$$
                  |U_Z'(1)-W_Z'(1)|\le Cn^2 p^6 R^{-3/2+b}.
$$
因此可将 (3) 的抽取平均换成 $\Delta B(tf_R)$，额外只付上式的常数倍。因 $s_0^3 D_B\le\epsilon^{1/4}$、$s_0^{-\alpha}\le\epsilon^{1/8}$、$3/2-b>3/4$，吸收 $p$ 的固定次幂即得 (2)。

## 用高斯规范恢复另一方向

对所有 $f\in\mathcal F$，小强度有 $|B_Z(tf)|\le Ct^4$，这是 Wick 与零场对称给出的统一 Taylor 界。大强度有 $|B_Z(tf)|\le C t^{4/3}$，由[单掩码稿 (4)](dynamics-current.md)乘 $\|f\|_1$ 得到。将强度按 $\epsilon^{1/40}$ 和 $\epsilon^{-1/8}$ 分开，中央用 (2)，得
$$
       \int_0^\infty [\Delta B(tf)]_+\,\frac{dt}{t^3}
                                             \le C\epsilon^{1/20}.
                                                                    \tag{5}
$$
确实低端花 $C\epsilon^{1/20}$，高端花 $C\epsilon^{1/12}$，中央至多 $C\epsilon^{1/10}(\epsilon^{-1/20}+|\log\epsilon|)$。由同稿 (3)，$\Delta K[f,f]\le C\epsilon^{1/20}$。

取 $s=\epsilon^{1/40}$。在用 $\psi-s\psi_z$ 时，截成非负造成的二点误差为任意固定次幂的 $O(s^N)$。因为在负部上 $\psi_z/\psi>s^{-1}$，故 $|x|\ge c\log(1/s)$，再用高斯尾及可积二点上盖。于是
$$
     \Delta K[\psi\pm s\psi_z,\psi\pm s\psi_z]
                   \le C\epsilon^{1/20},\qquad |z|\le2 .
$$
由 $\Delta K[\psi,\psi]=0$ 和 $K_Z[\psi_z,\psi_z]\le C$，得到
$$
                    |\Delta K[\psi,\psi_z]|
                            \le C\epsilon^{1/40}.                 \tag{6}
$$
两层都对粗格平移不变。把第一中心移到距零 $O(R^{-1})$ 的位置，再按高斯导数付 $O(R^{-1})$，故 (6) 也上盖任意两枚单位球内的平移窗。对 $\mathcal G$ 有 $|\Delta K[f,f]|\le C\epsilon^{1/40}$。再用 (5) 和来自 (3) 的带号积分值，得到
$$
                 \int_0^\infty|\Delta B(tf)|\,\frac{dt}{t^3}
                            \le C\epsilon^{1/40}.
$$
从 $1$ 到无穷积分恰恢复压强，因为 $B_Z(tf)/t^3=-\partial_t(P_Z(tf)/t^2)$。这给 (1) 第一行。

## 固定阶读数

在 $\mathcal G$ 上两份矩母函数由 Wick 一致有界，故它们的差也至多 $C\epsilon^{1/40}$。固定 $m\ge1$，在射线 $tf$ 上取节点 $0,h,\ldots,(2m-1)h$，其中 $h=\epsilon^{1/(80m)}/(2m)$。用这些值按次数 $2m-1$ 插值后取零点 $m$ 阶导数。系数绝对值和至多 $C_m h^{-m}$，Taylor 余项由 Wick 及指数矩上盖给 $C_m h^m$。故两份 $m$ 阶矩的差至多 $C_m\epsilon^{1/80}$。对单位球平移窗的各个子集之和先除以 $m$ 再作极化，得到 (1) 第二行。按[高斯平移的稠密性](../rigidity/response.md)，这些读数足以判别全律。

## 细网格先作任意平均

还有一种不允许正负误差相消的结论。令 $\pi$ 是整数倍率上的任意概率，允许随 $R$ 改变。在 (9) 的 $B$ 版本中把分子改成
$$
               \int B_{X_{kR}}(n\mathbf1_A)\,d\pi(k)
                       - B_{X_R}(n\mathbf1_A),
$$
仍按同一规则定义 $\epsilon$。另用[近端分离幂增益](../higher/power-fusion.md)。有一致的 $\gamma>0$，使
$$
      \sup_{f\in\mathcal G}\int
               |P_{X_{kR}}(f)-P_{X_R}(f)|^2\,d\pi(k)
                                             \le C\epsilon^\gamma . \tag{7}
$$
注意观察的是各个压力的平均，不能换成先混合场律再取压力。

写 $\Delta$ 为上述平均减去粗格，$X=X_R$，$Y=X_{kR}$。所有线性比较 (2)–(6) 照旧，故 $\mathcal G$ 上 $|\Delta P|+|\Delta K[f,f]|\le C\epsilon^{1/40}$。置
$$
       A_Z(h)=\tfrac12 K_Z[h,h]-P_Z(h)
                 =\int_0^1 B_Z(t h)\,\frac{dt}{t^3}.
$$
对任意有共同高斯上盖的一阶光滑非负源 $h$，若其梯度也有同类上盖，则 (5) 给 $\Delta A(h)\le C\epsilon^{1/20}$，从一到无穷积分也给 $\Delta P(h)\le C\epsilon^{1/20}$。这里仅用单向界，故无需这些源属于 $\mathcal G$。

将 $f$ 的系数和先定为一。令 $\eta=1/4000$、$r=\epsilon^\eta$、$s=r^{12}$。在 $r\le t\le1$ 取 $h=tf$。令 $\phi_{r,x}$ 为以 $x$ 为心的半径 $r$ 光滑概率窗，由固定紧支光滑窗缩放。若 $|x|\le\sqrt{\log(1/r)}$，则 $h\pm s\phi_{r,x}$ 都非负，且连同梯度有共同的高斯上盖。因为 $f$ 在该窗内至少 $c r^4$，扰动及其梯度分别至多 $C r^9,C r^8$，高斯上盖可取较小的衰减常数。

对 $P$ 作两侧一阶差商，对 $A$ 作对称二阶差商。中心值的双侧误差为 $O(\epsilon^{1/40})$，偏移值只用上述单向上盖，故
$$
 \begin{aligned}
       |\Delta m^h(\phi_{r,x})|&\le C(\epsilon^{1/40}/s+s r^{-2b}),\\
       \Delta (K-C^h)[\phi_{r,x},\phi_{r,x}]
                   &\le C(\epsilon^{1/40}/s^2+s^2 r^{-4b}).
 \end{aligned}                                                       \tag{8}
$$
余量由零场 Wick、$K[\phi_{r,x},\phi_{r,x}]\le C r^{-2b}$ 与沿线段倾斜密度的二阶矩上盖得到。两行均为 $O(r)$。

在每层取 $m=m_Z^h(\phi_{r,x})$。有
$$
   (K_Z-C_Z^h)[\phi_{r,x},\phi_{r,x}]
                  =m^2-E_h[Z(\phi_{r,x})^2-E Z(\phi_{r,x})^2].
$$
末项在乘 $f(x)$ 并对上述 $x$ 的球积分后为 $O(r^\delta)$，某个 $\delta>0$。这是[短对自平均 (4)](../entropy/recovery.md)的格胞证明。具体地，先在每枚单位盒内对零场中心平方作二范数估计。距 $O(r)$ 内用 Wick 近积分 $C r^{3-4b}$，远对按原格[分离率](../higher/power-fusion.md)得 $C |x-y|^{-4b}(r/|x-y|)^{\delta_0}$，因格宽不超过 $r$，取整只改常数。按单位盒用三角不等式，权为各盒内 $f$ 的上确界，它们的和一致有界。最后对倾斜密度用 Cauchy。于是由 (8) 及磁化一致上界，
$$
      \int f(x)\int
            |m_Y^h(\phi_{r,x})-m_X^h(\phi_{r,x})|^2\,d\pi(k)\,dx
                                               \le C r^{\delta'}
$$
对某个 $\delta'>0$ 成立，球外用高斯尾即可。将概率窗移到 $f$ 上的误差由一阶导数一范数给 $O(r)$。再按 $t$ 积分，用 Cauchy 并把 $[0,r]$ 的有界响应补回，得到 (7)。任意不超过一的系数和只需缩短积分上限。

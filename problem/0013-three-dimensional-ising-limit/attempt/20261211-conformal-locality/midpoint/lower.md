# 负高度的全质量列与磁列的角型延拓

Lacia。固定三维最近邻临界零场自由态。采用[对照算子 (1)–(2)](column.md)、[角铅笔 (3)][pencil]、[长度开带图 (1)–(5)][connection]及 t16v [短真长度 (1)–(2)][short]的候选前提。后一个输入强于[实边稿的定性投影 (1)](edge.md)，其证明另需变角通量估计。t16x [长度幂界对偶 (1)–(3)][dual]已把正幂用于 $\kappa U$ 的低质量端。本页给出磁列本身的角型延拓，另对全部自旋给出逐点弱反演。

## 约定与结论

在一份磁权概率上，记 $\mathcal E,\mathcal N$ 为全质量与全长度的角空间，$\mathcal V=\operatorname{Dom}\sqrt A$。写 $\mathsf S$ 为 [Mellin 对照](column.md)，把 $S$ 留给静止自旋整数算子，在对数质量 $x$ 的伸缩表示中是常值。令
$$
  \mathcal E_s=\operatorname{Dom}(1\vee|S|)^s,\qquad
   \|g\|_s=\|(1\vee|S|)^s g\|,\qquad B=M(1\vee |S|).
$$
$\beta_0>0$ 为[短真长度][short]所用指数，$0<\delta=d-1/2<1/4$，取 $0<b<\min(\beta_0,\delta)$。有

* $\mathsf S$ 从实边向下延拓到 $-b<\Im z<0$，取值于 $\mathcal L(\mathcal E_b,\mathcal N)$。对 $0<s<b$ 有
$$
       \boxed{\qquad \|\mathsf S(t-is)g\|\le C_s\|g\|_s
                      \qquad(t\in\mathbb R,\ g\in\mathcal E_b). \qquad} \tag{1}
$$
* 共同磁列 $\mathfrak m$ 在 $\Im z>-b$ 按 $\mathcal V$ 范数全纯。保留 [两次长度平移](../light/mellin.md)的 $b_\delta$ 相位约定，具体为 [对照算子 (1)](column.md)。对 $z=t+is,\ 0<s<b$，
$$
 \boxed{\begin{aligned}
       \mathsf S(\bar z)\mathbf e&= b_\delta(\bar z)\mathfrak m(\bar z),\\
       \mathsf S(z)^*\big(\mathfrak m(\bar z)/
                             \overline{b_\delta(z)}\big)&=\mathbf e,\\
       \|\mathfrak m(\bar z)\|&\le C_s |b_\delta(z)|
                                      \le C_s'(1+|t|)^s .
       \end{aligned}}                                               \tag{2}
$$
因此[逐点反演稿](column.md#不需延拓逆的圆周检验)的代价 $L(t+is)$ 一致有界。可在 $s$ 的任一内紧段上取共同常数。这里没有到达 $s=\delta$。
* 任何 $a$ 如[对照算子 (2)](column.md)，将该式中的图指数记为 $s_0$，则在 $0<s<\min(b,s_0)$，
$$
     \boxed{\qquad
        \|(1\vee|S|)^{-s}\widehat a_M(-t-is)\|
                     \le C_s\|\widehat a_\Lambda(t+is)\|.
               \qquad}                                              \tag{3}
$$
这不要求把任意全质量列延拓到角型域。

## 全质量列

对紧支光滑 $\phi$ 与 $g\in\mathcal E_b$，取 $a_M(x)=\phi(x)g$。短真长度估计给
$$
              \|\Lambda^{-s}a\|\le C_s\|B^s a\|
                                   \qquad (0<s\le b).
$$
故 $\widehat a_\Lambda(w)$ 对 $-b<\Im w<0$ 按 $\mathcal N$ 全纯，有局部 $\|g\|_b$ 上盖，并有实轴 $L^2$ 边值。用 $\widehat a_\Lambda(w)/\widehat\phi(-w)$ 定义 $\mathsf S(w)g$。局部总可取分母非零的 $\phi$，一致性同[对照算子](column.md)的交叉乘证明。取 $w=t-is$，Plancherel 给
$$
 \int\|\mathsf S(t-is)g\|^2 |\widehat\phi(-t+is)|^2\,dt
       \le C_s^2\|g\|_s^2\int|\widehat\phi(-t+is)|^2\,dt .
$$
可取 $e^{sx}\phi(x)$ 的变换模方为逼近任一点的近似单位，左边只需下半连续性，得 (1)。从 $s=b$ 的原图上盖与实边用复插值，或直接按[短真长度 (1)][short]分带求和，得到内紧段常数。

对 (3) 中的 $a$，固定 $g\in\mathcal E_b$，先在实边由酉性配对。取全纯延拓得
$$
       \langle g,\widehat a_M(-z)\rangle
                  =\langle\mathsf S(\bar z)g,\widehat a_\Lambda(z)\rangle .
$$
这里取实轴局部 $L^2$ 边值，两个波变换跨实轴全纯，故可用边界唯一性。由 (1) 及 $\mathcal E_b$ 在 $\mathcal E_s$ 中稠密，得 (3)。

## 磁列在角能量图内

对参考长度 $R$ 写 $p_z(R)=R^{-1/2+iz}$，令 $\chi$ 为在零端为零、$R\ge1$ 时为一的光滑截断，$L$ 表参考长度到实际 Hilbert 空间的等距磁嵌入。由[角铅笔 (3) 的证明][pencil]，在 $\Lambda>1$ 有
$$
          L(\chi p_z)(\lambda)=\lambda^{-1/2+iz}\mathfrak m(z)
                                      \qquad(\Im z>0)
$$
以 $d\lambda$ 为底测度。对 $\Im z\le0$ 只对左侧的局部化作延拓。将 $\chi p_z$ 按 $R\asymp D\ge1$ 作光滑二幂分片，另加一枚有界片。对第 $D$ 片的像 $u_D$，在 $z$ 的紧集上有
$$
       \|u_D\|\le C D^{-\Im z},\qquad
       \|M u_D\|\le C D^{-1-\Im z},\qquad
       \|\Lambda^{-b}u_D\|\le C D^{-b-\Im z}.
$$
第二式用[参考长度的微分式](multiplier.md#零点沿虚轴向上传播)，第三式用磁波自旋零、短真长度及质量幂插值。固定支在 $1<\Lambda<3$ 的光滑乘子 $\psi$。质量型的截断上盖
$$
         \|M\psi u_D\|\le C_\psi(\|Mu_D\|+
                                       \|\mathbf1_{1<\Lambda<3}u_D\|)
$$
可由 [08 的二重对易子][connection]对 $\exp(\pm i\arcsin(\psi/(2\|\psi\|_\infty)))$ 作型的非负判别式得到，亦见[商稿 (4)](../marginal/quotient.md#内部振子给出的衰减)。故 $\sum_D\psi u_D$ 在任一 $\Im z>-b$ 内紧集上于质量图局部一致全纯。右侧的幂乘 $\psi$ 在长度紧带内非零，用普通角偏内积的反向操作，即在长度变量上积掉该已知幂，得到 $\mathfrak m$ 的 $\mathcal N$ 值延拓。再由全纯唯一性，局部化后的波仍是 $\psi(\lambda)\lambda^{-1/2+iz}\mathfrak m(z)$。

此波在 08 联络稿的型坐标下有一个普通的对数长度导数，按 $\mathcal N$ 范数局部有界。用
$\|\sqrt A h\|\le\sqrt{P(t)[h]}+|t|\|h\|$
及 Fourier 等距，即得 $\mathfrak m$ 在 $\mathcal V$ 局部有界，因原有 $\mathcal N$ 全纯性，故也是 $\mathcal V$ 全纯。于是 [03 铅笔 (3)][pencil] 在整个延拓带照常成立。

## 反演相位

$\mathsf S(\bar z)\mathbf e=b_\delta(\bar z)\mathfrak m(\bar z)$ 由实边唯一性，带内 $b_\delta$ 无极点。由 (1) 和 $b_\delta(\bar z)=1/\overline{b_\delta(z)}$ 得 (2) 的范数估计，最后一个上盖直接是 Gamma 商的竖线渐近。第二式先在实边成立，因 $\mathsf S(t)$ 酉。其左端反全纯，实边的局部唯一性可按[对照算子](column.md)的局部商取值。说明随 $z$ 变化的角测试不会坏掉边值。取固定小实段，$\widehat\chi$ 在其邻域离零，用 $\chi(y)n$ 的质量变换之商表示 $\mathsf S(z)^*n$。该商在此段的内侧有一致 $L^2(dt)$ 界，至多 $C\|n\|_{\mathcal V}$，且收敛到相应边值。将 $\mathfrak m(\bar z)$ 在略大的盘中按 $\mathcal V$ 展开 Taylor 级数，逐项使用上述上盖即可。得 (2)。

特别由 (2) 及 $[\mathfrak m(-z)]^{\mathsf T}\mathfrak m(z)=1$ 在跨实轴带的延拓，$\mathfrak m$ 在此带无零点。上式的转置按实结构读。尚未证明反演代价能在包含 $i\delta$ 的圆周上对数积分。

[short]: ../../20261211-tangent-uniqueness/harnack/rotation/length.md
[dual]: ../../20261211-ising-kac-fold/generator/dual.md
[pencil]: ../../20261211-ising-c4-03-even-channel/support/parabola.md#平面波与型域
[connection]: ../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型

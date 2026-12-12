# 外片条件奇部的远端磁荷

本端 ising-09，Lacia。候选推导。与 01 端[递增性 (4)](../../20261211-c4-01-dilation-order/terminal/monotone.md)及[线性门槛 (7)](../../20261211-c4-01-dilation-order/terminal/linear.md)配套。该端在包住源的壁上读条件奇部，已知其磁荷等于原虚源磁荷。这里把条件集合放在**源外任意一小片**，给投影后磁荷的上盖。有限图部分依赖[有号管](../signed.md)、[删图相位](../mixture.md)及 t13t [双流删图](../../20261211-conformal-locality/choice/magnetic/delete.md)。

## 有限图

取有限零场铁磁图 $G$、首根前非负角 $v$。记 $M(v)=E\exp(i\sigma(v))$，$q_y(v)=E[\sigma_y\sin\sigma(v)]/M(v)$。令 $P$ 是任一批未放角的站，$D=G\setminus P$，$\tau=\sigma_P$。在 $D$ 上记
$$
    h_j(\tau)=\sum_{a\in P}J_{ja}\tau_a,\qquad b_j=h_j(+),\qquad
    Z_D(z)=E_{D,0}\exp(\sigma(z)).
$$
令 $\phi_D(h)=\arg Z_D(h+i v)$，从零角连续提升，设 $B=\phi_D(b)\le1/16$。这是把 $P$ 全钉正而其余站保持原图后的相位。定义
$$
        1+E_P(\tau)+i O_P(\tau)
                  =E[e^{i\sigma(v)}\mid\tau]/M(v).
$$
$O_P$ 是递增奇函数，$E_P$ 为均值零的偶函数。若 $\Delta$ 为任意两张逐站有序图样的差，则
$$
 \begin{aligned}
   &\Delta O_P\ge0,\quad |\Delta E_P|\le C B\,\Delta O_P,
          \quad \|O_P\|_\infty\le C B,\quad
                \|E_P\|_\infty\le C B^2,\\
   &\boxed{\qquad
      q_y(v)\ \ge\ c_B E[\sigma_y O_P]
             + \cos B\, E\big[\Im m_{D,y}(h(\tau)+i v)\big],
           \qquad c_B=e^{-2B\tan(4B)}\cos(4B).
         \qquad}                                                   \tag{1}
 \end{aligned}
$$
第二项约定在 $y\in P$ 时为零，此时 $q_y(v)=E[\sigma_yO_P]$。$m_{D,y}$ 是 $D$ 上的复磁化。两项都非负。更一般地，在 $D$ 上有
$$
      \boxed{\qquad
       \Re\Gamma_{D,jk}(h+i v)
               \ge c_B\Gamma_{D,jk}(h)
                  \qquad(|h|\le b).
          \qquad}                                                  \tag{2}
$$
实部逐项比较，无须实场同号。该式与[混合上盖 (4)](../mixture.md)方向相反，后者还带虚场独立增量。

### 相位盒中的协方差

对任一自由删域 $L\le D$，用删图相位比较及实场盒的单调性，有 $|\arg Z_L(h+i t v)|\le B$，$0\le t\le1$。定义
$$
         A_L(h,t)=\frac{Z_L(h+i t v)}{Z_L(h)M_L(t v)}.
$$
[有号管模比较 (1)](../signed.md)给 $|A_L|\ge1$。由[小相位递增性 (4) 的证明](../../20261211-c4-01-dilation-order/terminal/monotone.md#条件虚场的奇部本身递增)，沿每个实坐标有
$$
        |\partial_{h_j}\log |A_L(h,t)||\le
                   \tan(4B)\,\partial_{h_j}\arg A_L(h,t).
$$
因为给定 $h$ 时双流公式中的各删图比平方都在辐角 $[-4B,4B]$，沿虚剂量积分即可。两张不可比的实图样可分别经最小者比较。但对模的上盖只需从 $-b$ 算到 $b$ 的总振荡，将 $h$ 与 $0$ 都经一枚共同的较小向量 $h\wedge0$ 比较时，要避免将这个振荡算成两次。具体地，从 $0$ 到 $h\wedge0$ 再到 $h$ 得到相位变差 $2|\phi_D(h\wedge0)|+\phi_D(h)\le2B+\phi_D(h)$，也可经 $h\vee0$ 得 $2B-\phi_D(h)$。取小者，任一删图同样成立。于是
$$
                          1\le |A_L(h,t)|\le e^{2B\tan(4B)} .
$$
在 $L=D$ 上还可直接用[任意虚部的实模序](../deform/modulus.md)把 $h$ 换成 $b$ 来省去一次 $B$。为使 (2) 常数明确，以下均用这个加强，即 $|A_D(h,1)|\le e^{B\tan(4B)}$。该模序比较的是 $|Z_D(h+i v)/Z_D(h)|$，分母 $M_D(v)$ 与 $h$ 无关。

将 $L=D-K$ 记作双流带端分量 $K$ 的删域。在 (2) 的双流式中，复参数的每项与实参数的对应项之比恰为
$$
                      \left(\frac{M_L(v)}{M_D(v)}\right)^2
                       \left(\frac{A_L(h,1)}{A_D(h,1)}\right)^2 .
$$
第一因子至少为一，由删图压强的正系数。第二因子的模至少为 $e^{-2B\tan(4B)}$，辐角绝对值至多 $4B$。逐项取实部得 (2)。

### 条件图样与 FKG

令 $s=M(v)/M_D(v)=E_\tau A_D(h(\tau),1)$，期望在原图的零场边际上取。$s\le1$ 由删图序，$s\ge\cos B$ 由模下盖。故
$$
                  1+E_P+i O_P=A_D(h(\tau),1)/s,\qquad
                    1+E_P\ge\cos B .
$$
递增性和偶部差的上盖由 01 端上述 (4)，两项一致范数由相位、模及 $s$ 的上盖和下盖给出。

对 $y\notin P$ 置 $X(\tau)+iY(\tau)=m_{D,y}(h(\tau)+i v)$，$X_0(\tau)=E[\sigma_y\mid\tau]$。由[虚磁化非负](../tube.md)，$Y\ge0$。沿两张图样间的有序实场段积分 (2)，知 $X-c_B X_0$ 是递增实函数。用 $E O_P=0$ 和原零场边际的 FKG 得
$$
 \begin{aligned}
      q_y(v)&=E[(1+E_P)Y]+E[O_P X]\\
             &\ge \cos B\,E Y+c_B E[O_P X_0],
 \end{aligned}
$$
即 (1)。此处保留实部向上的实协方差比较，不能只以 $X$ 的非负性代替，因为实背景有符号。

## 实际原格上的外片

以下固定三维题定临界最近邻无限自由原格，$v$ 是首根前的非负有限支撑角，$P$ 与之不交且有限。假设全正条件相位严格小于 $1/16$。固定这些数据先自由耗尽，再按格上的远端泛函 $\ell$ 令 $y\to\infty$，得
$$
                  0\le\ell(O_P)\le c_B^{-1}J(v).
                                                                    \tag{3}
$$
这里 $J(v)=\ell(\sin\sigma(v))/M(v)$，上界可取以 $1/16$ 计算的统一常数。若连续端只沿一列格上使用该式，可以先对每张固定格表送远。

特别地，若 $P$ 是半宽 $r$ 的无源完整格盒，$z$ 为中心，则 $O_P$ 只读盒壁。按 05 端[清洁中转 (1)、(3)](../../20261211-ising-c4-05/relay.md)或 01 端[外片 (7)](../../20261211-c4-01-dilation-order/terminal/linear.md#外壁小片)，得
$$
  \boxed{\qquad
    q_z(v)\le C g(r)^2 J(v),\qquad
    \arg E[e^{i\sigma(v)}\mid\sigma_{Q_{\epsilon r}(z)}=+]
                                 \le C g(r) J(v)
    \qquad}                                                        \tag{4}
$$
其中 $\epsilon>0$ 取固定充分小，格盒取整，$g(r)$ 为原格轴向二点平方根。第一式用 $q_z(v)=E[O_P\sigma_z]$，在 $Q_{r/2}(z)$ 上以 $O_P$ 和远自旋作两个外递增读数。第二式用同一中转稿 (3) 的上盖，$E[O_P\mid Q_{\epsilon r}(z)\text{ 全正}]\lesssim q_z(v)/g(r)$，而条件复数的实部由 (1) 前的逐图样估计至少为 $\cos B$。条件角沿 $t v$ 在全正大盒的相位以下，故在此没有整圈歧义。此处小半径可以直接用单点中转。

(4) 不假设任何微观方差上盖，亦不显含 $1/(1-F(v))$。它仍要求外盒全正条件相位小。若相邻盒尺度从很小增到 $r$ 的过程中某一盒先失去这项前提，就不能把 (4) 直接迭代至那个半径。

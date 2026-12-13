# 弯折使最低奇双态线性分裂

使用[微弯谱](bend-spectrum.md)的几何及同列 E，$\theta$ 表正 $z$ 臂朝正 $x$ 转过的弧度，负臂不动。$\psi_T,\psi_S$ 是直线中关于 $y$ 镜偶、奇的两个单位最低磁态。记 $d=d_*$，$c_*$ 取[位移三点 (1)](line-triangle.md)的实际位移单位，即 $\langle\psi_S(\infty)\mathbb D_x(1)\psi_S(0)\rangle$。则归一概率径向半群在两个镜类型上的最低奇能级满足
$$
          \boxed{\qquad
               d_T(\theta)=d+c_*\theta+O(|\theta|^{1+\eta}),
                   \qquad
               d_S(\theta)=d-c_*\theta+O(|\theta|^{1+\eta}),
               \qquad c_*\ne0 .
                   \qquad}                                                  \tag{1}
$$
某个 $\eta>0$。因而未区分镜类型时的最低能量为 $d-|c_*|\,|\theta|+O(|\theta|^{1+\eta})$。充分小非零折角上最低奇能级单重，仍有两枚低于一的奇态。真空按各自带线律归零，(1) 计算的是相对能量。

## 在一条直线上计算微分

固定类型 $i$，沿用[极点稿 (2)–(3)](bend-pole.md)。令 $F$ 的支撑在半径 $1/4$ 内一枚固定紧环，方向离折叠镜面有正距，最低投影平方为 $w_0>0$。外读数 $\widetilde F_n$ 为反演后再放大 $2^n$ 的窗口，含磁单位。按[射线转动 (1)](ray-motion.md)有
$$
               a_n'(0)=\sum_{j\in\mathbb Z} E_0[F Q_j\widetilde F_n],
          \qquad Q_j=\int_{2^j}^{2^{j+1}} r\,\mathbb D_x(r)\,dr .            \tag{2}
$$
此处 $r$ 是正轴坐标。直线上的位移一点评价为零，归一化导数没有另一项。

在 $0\le j<n$ 的每一段，$Q_j$ 用[壳投影 (2)](line-shell.md)读为统一有界函数，支在 $2^{j-1}<|x|<2^{j+2}$ 中。可以分为固定有限份。给内外球面后，将两端柱向量分别传到这段的左右球面。直线径向谱离散，所选类型的底态单重且有隙。因此有某 $\gamma>0$，
$$
         E_0[F Q_j\widetilde F_n]
          =w_0\, 2^{-nd} c_i\log 2
             +O\left(2^{-nd}
                    [2^{-\gamma j}+2^{-\gamma(n-1-j)}]\right),              \tag{3}
$$
其中 $c_i=\langle\psi_i(\infty)\mathbb D_x(1)\psi_i(0)\rangle$。首末有界个档只须 $O(2^{-nd})$ 上盖，近端柱函数可不作底态替换。主项归一可直接把内态换为 $\psi_i(0)$，把外态换为它的反演再伸缩 $2^n$，得到因子 $2^{-nd}$。按[初级三点](line-triangle.md)，其余积分为 $\int_{2^j}^{2^{j+1}} c_i\,dr/r$。这处理了代用壳本身的宽度，不另按空白传递重复计时。

$j<0$ 时，把外端先投到单位球面，投影上确界至多 $C 2^{-nd}$，由正时间核平滑和相应奇谱底。$j$ 充分负时，$Q_j$ 是靠原点的有界中心化偶壳函数，按[最优偶混合 (1)](line-even.md)在连续场的外部版本另付 $C2^{2j}$。其余固定档照常取远离 $F$ 的小壳。$j\ge n$ 由球反演对称得到相同尾界，因 $r\mathbb D_x(r)\,dr$ 在径向反演搬移时正好按反向区间读，见[位移搬移 (3)](line-triangle.md)。故 (2) 给
$$
                   a_n'(0)=2^{-nd}(n w_0 c_i\log 2+O(1)).
$$
比较[极点系数 (3)](bend-pole.md)，得 $\lambda_0'/\lambda_0=c_i\log 2$，即 $d_i'(0)=-c_i$。半周转动给 $c_T=-c_S$。按本页标架还有 $c_S>0$。事实上[三点 (2)](line-triangle.md)为正，真实 $y$ 位移是 $V$ 乘以负系数，所以 $\langle\psi_T(\infty)\psi_S(0)\mathbb D_y(1)\rangle<0$。正四分之一转动将 $\mathbb D_y$ 送到 $-\mathbb D_x$，两奇态分别送到 $(\psi_T+\psi_S)/\sqrt2,(-\psi_T+\psi_S)/\sqrt2$，故该负值为 $-c_S$。这证明 (1)，在正折角时 $S$ 支较低。这一提取没有在未标定的角度间直接比较球面 Hilbert 空间上的算子差。

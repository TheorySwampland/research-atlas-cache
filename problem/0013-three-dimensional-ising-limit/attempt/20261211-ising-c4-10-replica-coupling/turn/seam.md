# 单条直缝也能处理横跨它的更新片

ising-max-10，Lacia。沿用[窄条 (1)–(4)](strip.md)、07 [分离更新 (1)–(8)][gap]（262931ba，Git blob d11752ac）、t16w [前缀 (1)–(3)][prefix]（ff5cdb1a）及其候选上游。工作在题定任意实际切线的真面。以下用最大范数。$\Omega=1$，单位向量 $z$，记 $\Delta(B)=|\langle z,Bz\rangle-\langle\Omega,B\Omega\rangle|$。$P_U$ 给出 $U$ 外全部记录，$D_U=1-P_U$。

## 单环估计

取固定形状矩形 $U$ 在 $d/2<|(x,y)|<4d$，允许横跨 $x=0$。令
$$
 \begin{gathered}
       m\gg 1,\quad S=\sqrt m,\quad r=d/S,\quad R=d S,\quad
          h=d m^{-3},\quad w=d/m,\\
       V=\{r<|(x,y)|<R\},\qquad G=V\cap\{|x|\le h\},
                  \quad E=V\setminus G .
 \end{gathered}
$$
以 $\epsilon_2$ 表 $E$ 两侧略扩张后的**联合**局域代数中，收缩的 $\Delta$ 上盖。可取扩张宽 $h/10$。以 $\epsilon_1$ 表 $r/2<|y|<2R$ 时以 $(0,y)$ 为心、半径 $c_0|y|$ 的每个方片中收缩的 $\Delta$ 上盖，$c_0$ 固定充分小。局域代数只需包含面乘法和有缓冲的重抽。对 $p>1$ 为 07 所用的严格壁臂幂，有
$$
           \boxed{\quad
               \|D_U z\|^2\le C\left(\epsilon_2+
                              m^{7/2}\epsilon_1 +m^{-p}\right).
                   \quad}                                          \tag{1}
$$
以下随时可减小 $p$。同样可只用上述收缩投影的估计。

## 缝与两翼

以 $L$ 为窄条 (4) 的固定常数，令 $W=U\cap\{|x|<Lw\}$，$B=U\cap\{|x|>w\}$。由该式只需要估计 $D_W,D_B$。沿用 07 先在细原格面证明的方式。对 $G$ 沿 $y$ 以 $h$ 分块，对 $W$ 以 $w$ 分块。各自任意额外块给定以后，序号差 $j$ 的条件最大相关至多 $C(1+j)^{-2\alpha}$，$\alpha>1/2$。可在空处插入空块。按前缀 (3)，各自整体方差由固定倍小邻域的重抽方差之和上盖。用分离更新 (5) 的证明，以半径 $c_0|y|$ 的局部更新替代小邻域真实重抽，得
$$
 \begin{aligned}
     \|D_W z\|^2&\le C m(\epsilon_1+m^{-2p}),\\
     \|D_G z\|^2&\le C\left((R/h)\epsilon_1+(h/r)^{2p-1}\right).
 \end{aligned}                                                       \tag{2}
$$
第二行的确定项是 $\sum_{jh\gtrsim r}(h/(jh))^{2p}$，缩短靠近端部的区间不增加代价。空块附近可直接用外接方片。

令 $Q=Q_{B,E}$，即在固定其它记录的纤维中，以只看 $E\setminus B$ 的参考律作 07 的局域重抽。该投影属于两翼的联合代数。具体取两翼上 $B$ 的两部分各自有缓冲的局部重抽，缓冲不碰 $G$。两份参考分布只读各自缓冲，两个更新的乘积在乘积坐标中投影到这两份参考分布平方根的乘积。以 $B$ 给定 $E\setminus B$ 的联合密度平方根除该乘积，两侧各乘一次即为 $Q$。乘子只读 $E$，对每一固定几何由正距比较有界，这里不取其关于 $m$ 的界。任一边为空则只作另一边。

## 参考分布的平方根

记 $u,e,g,c$ 依次为 $B,E\setminus B,G,V^c$ 的记录。写
$$
       \nu_e(du)=\pi(du\mid e),\qquad
       f(u,e,g,c)=\frac{\pi(u\mid e,g,c)}{\nu_e(u)} .
$$
在格上用概率或密度比。对每一个 $u,e,c$ 有
$$
    \boxed{\quad
       \int(\sqrt f-1)^2\,\pi(dg\mid e,c)
          \le C b^2,\qquad
       b^2=S^{-2p}+(d/h)(h/w)^{2p}.
        \quad}                                                      \tag{3}
$$
需要避免支付 $B$ 长度除以 $w$ 的指数。

先固定一枚 $c_*$，用 $\pi(dg\mid e)$ 作积分。对所有 $g$，更改 $c$ 的对数振荡为 $O(S^{-p})$，由分离更新 (3) 先处理内孔再处理外端，因为 $B$ 始终在中央固定倍率范围内。故
$\int f(u,e,g,c_*)\,\pi(dg\mid e)=1+O(S^{-p})$。对 $\sqrt{f(u,e,g,c_*)}$ 用缝上的前缀 (3)。重抽中心在 $y$ 的固定倍小块时，固定其余 $g$，给定的整面只在该块和 $B$ 留缺口，按实场赔率和贴壁臂，对数振荡至多
$$
            C(h/w)^p\quad (|y|\le 8d),\qquad
            C(h/|y|)^p\quad (|y|>8d).
$$
小块接近端部时仍已给定 $c_*$。若对数振荡为 $a<1$，条件方差至多 $C a^2$ 乘该条件下的 $f$ 均值。平均求和即给方差上盖 $C(d/h)(h/w)^{2p}$。再用平方均值接近一，得 (3) 的无 $c$ 积分版本。

缩短两端，$g_0$ 只留 $4r<|y|<R/4$。分离更新 (3) 在较短环上仍适用，故可将上述 $\sqrt f$ 和 (3) 所用的 $\sqrt f$ 同时换成
$\sqrt{\pi(u\mid e,g_0)/\nu_e(u)}$，乘性误差 $1+O(S^{-p})$。用 $|ab-1|\le |a||b-1|+|a-1|$ 即可。对缩短后的缝，$\pi(dg_0\mid e,c)\le C\pi(dg_0\mid e)$，只要依次与内孔及外端作固定比例比较，按分离更新 (7) 后的论证。故 (3) 成立。

## 与真实投影比较

给定 $e,c$，取 $v=P_G z$，它在各个 $g$ 纤维上都是同一份 $v_0(u)$。乘 $\sqrt f$ 进 $L^2(\nu_e)$，$P_B,Q$ 分别投到 $\sqrt f,1$ 两条单位直线。于是
$$
 \|(P_B-Q)v\|_{e,g,c}
       \le 2\|(\sqrt f-1)v_0\|_{\nu_e}
                  +2\|\sqrt f-1\|_{\nu_e}\|v_0\|_{\nu_e}.
$$
先把输入 $\sqrt f v_0$ 换成 $v_0$，再比较投影即可。按 (3) 积分两项平方，总和至多 $C b^2\|v_0\|_{\nu_e}^2$。同一式也给 $\int f\,\pi(dg\mid e,c)\ge(1-C b)^2$ 逐 $u$ 成立，故 $\|v_0\|_{\nu_e}^2\le C\|v\|_{e,c}^2$。这给
$$
                  \|(P_B-Q)P_G\|\le C b.                           \tag{4}
$$
特别 $1-Q$ 的真空期望至多 $C b^2$。因此
$$
        \|D_B z\|\le(\epsilon_2+C b^2)^{1/2}
                             + C b+2\|D_G z\|.
$$
这里 $b^2=m^{-p}+m^{3-4p}=O(m^{-p})$。与 (2) 及窄条 (4) 合并得 (1)。

格上最后的不等式先保留具体有限份局域投影的 $\Delta$，再以 07 [分离更新末节][gap]用的 t16v [普通投影 (2)][ordinary]及[局域投影 (1)–(4)][local]传到真面。对于两翼的参考律，正距比较与切带逐个矩形施行，或以 $B$ 的两份局部参考为基准，在共同给定记录下分两步写联合律的密度比。所有缓冲在固定几何均严格为正。最后按二次逼近和有界性才换成上述 $\epsilon_1,\epsilon_2$。本页不需缝两边代数在零缝宽处的识别。

[gap]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md
[prefix]: ../../20261211-conformal-locality/escape/block/prefix.md
[ordinary]: ../../20261211-tangent-uniqueness/fk/subplane.md
[local]: ../../20261211-tangent-uniqueness/fk/projection.md
